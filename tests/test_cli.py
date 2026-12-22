from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_4f8faf():
    raw = [" echo ", "cache\n", "  ", "cobalt"]
    assert process_data(raw) == ["echo", "cache", "cobalt"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
