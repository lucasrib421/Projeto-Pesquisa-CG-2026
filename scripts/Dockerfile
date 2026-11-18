FROM ubuntu:26.04

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential cmake ninja-build pkg-config python3 \
    libglew-dev qt6-base-dev qt6-base-dev-tools qt6-svg-dev libqt6opengl6-dev \
    libgl1-mesa-dri libglx-mesa0 libxcb-cursor0 xvfb xauth \
    && rm -rf /var/lib/apt/lists/* \
    && install -d -m 1777 /tmp/.X11-unix

ENV LANG=C.UTF-8
