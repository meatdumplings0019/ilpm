from ilinstall_cli.init import init_command
from ilinstall_cli.install import install_command
from ilinstall_cli.uninstall import uninstall_command


def add(app):
    def init():
        app.add_command("init", "🛠️ 初始化项目配置")
        app.add_sub_argument("init", "path", default=".", nargs="?")
        app.add_sub_argument("init", "--force", "-f", "store_true", default=False)

        app.set_sub_main_func("init", init_command, app)

    def install():
        app.add_command("install", "💿 安装python包")
        app.add_sub_argument("install", "packages", nargs="+")

        app.set_sub_main_func("install", install_command, app)

    def uninstall():
        app.add_command("uninstall", "💿 卸载python包")
        app.add_sub_argument("uninstall", "packages", nargs="+")

        app.set_sub_main_func("uninstall", uninstall_command, app)

    init()
    install()
    uninstall()