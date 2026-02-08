from rushclis import RushCli

from ilpm.version import __version__
from ilpm_cli.add import add


class Cli(RushCli):
    def __init__(self):
        super().__init__("ilpm", __version__)

        add(self)