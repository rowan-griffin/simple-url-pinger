from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_c108fa():
    raw = [" delta ", "foxtrot\n", "  ", "prism"]
    assert process_data(raw) == ["delta", "foxtrot", "prism"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
