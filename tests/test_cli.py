"""Check that the finn-nrt and finn-raster command-line tools run."""
import pytest

from finn_py import cli


@pytest.mark.parametrize("main", [cli.nrt_main, cli.raster_main])
def test_cli_help(main, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "usage" in capsys.readouterr().out
