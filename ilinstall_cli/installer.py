from typing import Optional

from ilinstall.data import IlPMData
from ilinstall.install import IlPM
from ilinstall_cli.data import PackageData


class PackageManager(IlPM):
    @staticmethod
    def from_data(path: str) -> Optional[IlPMData]:
        package_config = PackageData(path)

        if not package_config.is_file():
            raise FileNotFoundError(f"{package_config.path} dont exist!")

        return package_config

    @property
    def url(self) -> str:
        return "https://pypi.org/simple"


    @property
    def venv(self) -> str:
        return self.data.get("venv", ".venv")