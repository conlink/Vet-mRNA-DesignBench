from click.testing import CliRunner

from vet_mrna_designbench.cli import main


def test_cli_version() -> None:
    result = CliRunner().invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output
