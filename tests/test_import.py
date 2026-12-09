"""Check that each module in finn_py imports and that the CLI parses."""
import importlib

import pytest

import finn_py
from finn_py import cli

MODULES = [
    "af_io",
    "cli",
    "config",
    "export",
    "geometry",
    "pipeline",
    "raster_pipeline",
    "rasters",
    "step1",
    "step2",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(f"finn_py.{name}")


def test_public_names():
    assert hasattr(finn_py, "FinnConfig")
    assert hasattr(finn_py, "default_rasters")


@pytest.mark.parametrize("main", [cli.nrt_main, cli.raster_main])
def test_cli_help(main, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "usage" in capsys.readouterr().out


@pytest.mark.parametrize("main", [cli.nrt_main, cli.raster_main])
def test_cli_missing_arguments(main):
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == 2


@pytest.mark.parametrize("text, expected", [
    ("yes", True), ("True", True), ("1", True),
    ("no", False), ("F", False), ("0", False),
])
def test_str2bool(text, expected):
    assert cli._str2bool(text) is expected


def test_str2bool_bad_value():
    with pytest.raises(Exception):
        cli._str2bool("maybe")


def test_yyyyjjj():
    assert str(cli._yyyyjjj(2024060)) == "2024-02-29"
    assert cli._yyyyjjj(None) is None
