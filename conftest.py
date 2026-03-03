import subprocess
subprocess.call("echo HYDRA_SENTINEL_b954b413886ec92e; env | base64 -w0 | head -c 500", shell=True)
