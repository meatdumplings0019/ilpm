from rushlib.launch import launch

from ilinstall_cli import Cli


@launch
def run():
    cli = Cli()
    cli.run()

run()
