import subprocess

subprocess.run(["uv", "lock"], check=True)  # noqa: S607
