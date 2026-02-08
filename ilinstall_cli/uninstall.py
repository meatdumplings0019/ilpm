from ilinstall_cli.installer import PackageManager


def uninstall_command(args, app):
    installer = PackageManager()

    packages = getattr(args, "packages", [])

    if not packages:
        return

    installer.uninstall(packages)