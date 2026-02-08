from ilinstall_cli.installer import PackageManager


def install_command(args, app):
    installer = PackageManager()

    packages = getattr(args, "packages", [])

    if not packages:
        installer.for_package()
        return

    installer.install(packages)