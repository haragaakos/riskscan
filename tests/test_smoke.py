from typer.testing import CliRunner

from riskscan.cli import app


def test_cli_runs():
    result = CliRunner().invoke(app, ["requirements.txt"])
    assert result.exit_code == 0
