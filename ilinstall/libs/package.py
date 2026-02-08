import subprocess

from ilinstall.libs.version import get_package_version


def is_package_installed(venv, pkg):
    try:
        get_package_version(venv, pkg)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
