import sys

# Slugifying the project name can still leave a leading digit or nothing at all.
for name in ("{{ cookiecutter.__package_name }}", "{{ cookiecutter.__app_label }}"):
    if not name.isidentifier():
        sys.exit(f"{name!r} is not a valid identifier, choose another project name.")
