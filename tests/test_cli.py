from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_21a967():
    raw = [" echo ", "delta\n", "  ", "cache"]
    assert process_data(raw) == ["echo", "delta", "cache"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
