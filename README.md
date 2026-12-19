# rc-blender-pod

A ready render pod image: Blender 5.3.1, the GPU (EGL) libraries EEVEE needs headless, and CC0 assets from Poly Haven
(https://polyhaven.com, public domain). GitHub Actions builds it and pushes `ghcr.io/<owner>/rc-blender-pod:latest`.
Holds no film and no engine code. Use it as the image of a RunPod pod (container disk >= 20 GB).
