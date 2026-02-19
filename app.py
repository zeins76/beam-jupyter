from beam import function

@function(
    gpu="H100",
    cpu=4,
    memory="16Gi",
    timeout=3600,
)
def start():
    import os
    os.system("pip install jupyterlab")
    os.system("jupyter lab --ip=0.0.0.0 --port=8888 --no-browser --allow-root")
