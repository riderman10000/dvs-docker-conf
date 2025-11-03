FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive

# basic tools
RUN apt-get update && apt-get install -y \
    software-properties-common \
    wget curl git sudo \
    && rm -rf /var/lib/apt/lists/*

# iniVation + toolchain PPAs (per docs)
RUN add-apt-repository ppa:ubuntu-toolchain-r/test -y && \
    add-apt-repository ppa:inivation-ppa/inivation -y && \
    apt-get update && \
    apt-get install -y \
      git \
      gcc-13 g++-13 \
      cmake \
      boost-inivation \
      libopencv-dev \
      libeigen3-dev \
      libfmt-dev \
      liblz4-dev \
      libzstd-dev \
      libssl-dev \
      libusb-1.0-0-dev \
      dv-runtime dv-gui dv-processing dv-processing-python \
      python3 python3-pip \
      && rm -rf /var/lib/apt/lists/*

# gui libraries to port opencv 
RUN sudo apt-get update && sudo apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    libx11-6 \
    libxext6 \
    libsm6 \
    libxrender1 \
    libxcb1 \
    libxcb-xinerama0 \
    libxkbcommon-x11-0 \
    libx11-xcb1 \
    qtbase5-dev \
    qtbase5-dev-tools

# non-root user (optional but nice)
RUN useradd -ms /bin/bash dev && echo "dev ALL=(ALL) NOPASSWD:ALL" >> /etc/sudoers
USER dev
WORKDIR /home/dev
