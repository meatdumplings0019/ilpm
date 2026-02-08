from rushlib.launch import launch

from ilpm_cli import Cli


@launch
def run():
    cli = Cli()
    cli.run()

run()
