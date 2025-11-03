#!/usr/bin/env python3
import os
import sys
import time

print("=== Checking /dev/bus/usb inside container ===")
if not os.path.exists("/dev/bus/usb"):
    print("ERROR: /dev/bus/usb does not exist. Did you pass --device /dev/bus/usb:/dev/bus/usb ?")
    sys.exit(1)

for root, dirs, files in os.walk("/dev/bus/usb"):
    for f in files:
        print("  ", os.path.join(root, f))

print("\n=== Trying to import dv_processing ===")
try:
    import dv_processing as dv
    print("dv_processing imported successfully from:", dv.__file__)
except Exception as e:
    print("ERROR: could not import dv_processing:", e)
    sys.exit(1)

print("\n=== Discovering cameras with dv.io.camera.discover() ===")
try:
    cameras = dv.io.camera.discover()
    print(f"Device discovery: found {len(cameras)} devices.")
    for cam in cameras:
        print(f"  Detected device [{cam}]")
    if len(cameras) == 0:
        print("No cameras discovered. If one is connected, this is likely a USB/udev/permissions issue.")
except Exception as e:
    print("ERROR: camera discovery failed:", e)
    sys.exit(1)

print("\n=== Opening a camera with dv.io.camera.open() ===")
try:
    # Open the first camera found (new API)
    capture = dv.io.camera.open()
    print(f"Opened [{capture.getCameraName()}] camera, it provides:")

    if capture.isEventStreamAvailable():
        res = capture.getEventResolution()
        print(f"  * Events at ({res[0]} x {res[1]})")
    if capture.isFrameStreamAvailable():
        res = capture.getFrameResolution()
        print(f"  * Frames at ({res[0]} x {res[1]})")
    if capture.isImuStreamAvailable():
        print("  * IMU measurements")
    if capture.isTriggerStreamAvailable():
        print("  * Triggers")

    print("\n=== Reading a few event batches (non-blocking) ===")
    # Try for ~2 seconds
    end_time = time.time() + 2.0
    got_any_events = False

    while time.time() < end_time and capture.isRunning():
        events = capture.getNextEventBatch()
        if events is not None:
            got_any_events = True
            print(f"Received events in [{events.getLowestTime()} ; {events.getHighestTime()}]")
            break
        else:
            time.sleep(0.001)

    if not got_any_events:
        print("No events received in 2 seconds – camera might be idle, lens cap on, or not streaming events yet.")

    print("\nClosing camera.")
    capture.close()

except Exception as e:
    print("ERROR: failed to open or read from camera:", repr(e))
    sys.exit(1)

print("\n✅ USB is visible and dv-processing 2.x can talk to the camera (API test passed).")
