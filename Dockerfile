# Ready render pod for the Ricks Clips film engine: Blender 5.3.1 + the GPU/EGL libs EEVEE needs + every CC0 Poly Haven asset
# the engine uses (fetch_assets.py + cabin), so a new pod is ready in ~1 min instead of 6-8. Holds NO film or engine code:
# the film pack (~8 MB: engine, our own small textures, shots) is uploaded per film. Base = the RunPod image the pods already used.
FROM runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404
ENV NVIDIA_DRIVER_CAPABILITIES=all ENGINE_ASSETS=/opt/rc/assets DEBIAN_FRONTEND=noninteractive
RUN apt-get update -qq && apt-get install -y -qq ffmpeg libxi6 libxrender1 libxkbcommon0 libsm6 libgl1 libegl1 libxfixes3 libxxf86vm1 \
    && rm -rf /var/lib/apt/lists/*
RUN wget -q https://download.blender.org/release/Blender5.3/blender-5.3.1-linux-x64.tar.xz \
    && tar xf blender-5.3.1-linux-x64.tar.xz -C /opt && rm blender-5.3.1-linux-x64.tar.xz \
    && ln -s /opt/blender-5.3.1-linux-x64/blender /usr/local/bin/blender
RUN pip install -q --break-system-packages OpenEXR numpy
COPY fetch/ /opt/rc/fetch/
RUN cd /opt/rc/fetch && python3 fetch_assets.py && python3 fetch_assets.py cabin \
    && echo "assets: $(du -sh /opt/rc/assets | cut -f1)" && test -d /opt/rc/assets/ph_models && test -d /opt/rc/assets/tex_ph
