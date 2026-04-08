from fastix import APP_NAME, CLI_NAME, __version__


def test_public_metadata_constants() -> None:
    assert APP_NAME == "Fastix"
    assert CLI_NAME == "fastix"
    assert __version__ == "0.2.1"
