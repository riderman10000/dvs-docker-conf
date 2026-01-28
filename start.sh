# docker run --rm -it \
#   --net=host \
#   --device /dev/bus/usb:/dev/bus/usb \
#   dvs-dev:22 bash

# sudo docker run --rm -it -v ./source:/source dvs-dev:22 bash


sudo docker run -it \
    --user dev \
    --network host \
    --ipc host \
    --device /dev/bus/usb:/dev/bus/usb \
    -v ./source:/my_source_code \
    -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
    -e DISPLAY=$DISPLAY \
    dvs-dev:22 bash
