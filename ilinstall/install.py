import re
import subprocess
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional

from rushlib.output import print_red
from rushlib.system import SystemConsole

from ilinstall.data import IlPMData
from ilinstall.libs.package import is_package_installed
from ilinstall.libs.pip import pip_command
from ilinstall.libs.version import get_package_version


class PackageInfo:
    def __init__(self, name, version):
        self.name = name
        self.version = version

    def __str__(self) -> str:
        return f'{self.name}{f"=={self.version}" if self.version else ""}'


class IlPM(ABC):
    def __init__(self, path=Path.cwd()):
        self.path = path

        self.data = self.from_data(str(path))

    @staticmethod
    @abstractmethod
    def from_data(path: str) -> Optional[IlPMData]:
        pass

    @property
    def dependencies(self) -> dict:
        return self.data.get("dependencies", {})

    @property
    @abstractmethod
    def url(self) -> str:
        pass

    @property
    @abstractmethod
    def venv(self) -> str:
        pass

    @property
    def dev_dependencies(self) -> dict:
        return self.data.get("devDependencies", {})

    def get_dependencies(self, name, dev: bool = False) -> str:
        return self.dependencies.get(name, None) if not dev else self.get_dev_dependencies(name)

    def get_dev_dependencies(self, name) -> str:
        return self.dev_dependencies.get(name, None)

    def get_all_dependencies(self) -> list[str]:
        return [i for i in self.dependencies.keys()]

    def get_all_dev_dependencies(self) -> list[str]:
        return [i for i in self.dev_dependencies.keys()]

    def _collect(self, packages, dev):
        to_install = []

        for pkg in packages:
            match = re.match(r"([a-zA-Z0-9_-]+)(.*)", pkg)
            if match:
                pkg_name = match.group(1)
                version_spec = match.group(2).strip()
                if not version_spec:
                    version = self.get_dependencies(pkg_name, dev)
                    version_spec = f'{f"{version}" if version else ""}'

                to_install.append(PackageInfo(pkg_name, version_spec))
            else:
                raise ValueError(f"{pkg} is not a valid package name")

        return to_install

    def install(self, packages, dev: bool = False):
        to_install = self._collect(packages, dev)

        total = len(to_install)

        def _install(pkgs):
            sources = []

            for p in pkgs:
                if is_package_installed(self.venv, str(p)):
                    if p.version == get_package_version(self.venv, p.name) or not p.version:
                        sources.append((p, False))
                    else:
                        sources.append((p, True))

            return sources

        to_install = _install(to_install)

        if len(to_install) <= 0:
            return

        installed = 0

        for p, i in to_install:
            if i:
                installed += 1

        print(f"共有 {total} 个包, 已安装 {total - installed} 个包, 将安装 {installed} 个包")

        for pkg, i in to_install:
            if i:
                cmd = [
                    *pip_command(self.venv),
                    "install",
                    *str(pkg),
                    "-i",
                    self.url
                ]

                try:
                    SystemConsole.execute(cmd, capture_output=True, check=True)
                    print(f"Collecting {pkg.name}")
                except subprocess.CalledProcessError:
                    print_red("发生错误.")
                    return
            else:
                print(f"Requirement already satisfied {pkg.name}")

        print(f"安装完成, 已安装 {", ".join([i.name for i, j in to_install])}")

        for pkg in [i.name for i, j in to_install]:
            self.data.write(f"{"dependencies" if not dev else "devDependencies"}", get_package_version(self.venv, pkg),
                            pkg)

    def for_package(self):
        self.install(self.get_all_dependencies(), False)
        self.install(self.get_all_dev_dependencies(), True)

    def uninstall(self, packages, dev: bool = False):
        to_uninstall = self._collect(packages, dev)

        total = len(to_uninstall)

        print(f"将卸载 {total} 个包.")

        for pkg in to_uninstall:
            cmd = [
                *pip_command(self.venv),
                "uninstall",
                *pkg.name,
                "-y"
            ]

            try:
                SystemConsole.execute(cmd, capture_output=True, check=True)
                print(f"Uninstalling {pkg.name}")
            except subprocess.CalledProcessError:
                print_red(f"发生错误")
                return

        print(f"卸载完成, 已卸载 {", ".join([i.name for i in to_uninstall])}")

        for pkg in [i.name for i in to_uninstall]:
            if not self.get_dependencies(pkg, dev) is None:
                self.data.delete(f"{"dependencies" if not dev else "devDependencies"}", pkg)
