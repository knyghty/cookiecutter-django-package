import subprocess

# CI installs with `uv sync --frozen`, so the project needs a lockfile from the start.
subprocess.run(["uv", "lock"], check=True)  # noqa: S607
