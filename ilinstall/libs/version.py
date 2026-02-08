from rushlib.system import SystemConsole
from ilinstall.libs import venv_path

def get_package_version(venv, pkg):
    return SystemConsole.execute([f"{venv_path(venv)}", "-c", f"from importlib.metadata import version;print(version(\"{pkg.split("==")[0]}\"))"], shell=True, capture_output=True, check=True).stdout.strip()

