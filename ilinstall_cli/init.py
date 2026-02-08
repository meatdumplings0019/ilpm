from pathlib import Path

from rushlib.file import FolderStream

from ilinstall_cli.data import PackageData


def init_command(args, app):
    path = Path(getattr(args, "path", Path.cwd()))

    fs = FolderStream(path).create()

    package = PackageData(path)
    package.create(path, getattr(args, "force", False))

    print("创建成功!\n")