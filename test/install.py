from typing import Optional

from ilinstall.data import IlPMData
from ilinstall.install import IlPM


class TmpData(IlPMData):
    FILENAME = "tmp.json"

class TmpInstall(IlPM):
    @property
    def url(self) -> str:
        return "https://pypi.org/simple"

    @property
    def venv(self) -> str:
        return ".venv"

    @staticmethod
    def from_data(path: str) -> Optional[IlPMData]:
        return TmpData()

TmpData().create()

tmp = TmpInstall()
tmp.for_package()
tmp.uninstall(["build"])