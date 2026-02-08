from rushclis import RushCli

from ilinstall.version import __version__
from ilinstall_cli.add import add


class Cli(RushCli):
    def __init__(self):
        super().__init__("ilinstall", __version__)

        add(self)