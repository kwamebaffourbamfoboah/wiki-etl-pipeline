import logging
from unittest.mock import MagicMock, patch

import pytest
import requests

import main as pipeline
from extract import ExtractError, extract


def test_network_failure_raises_extract_error():
    with patch("extract.requests.get", side_effect=requests.ConnectionError("no internet")):
        with pytest.raises(ExtractError, match="Could not download"):
            extract("http://fake.url")


def test_bad_http_status_raises_extract_error():
    fake_response = MagicMock()
    fake_response.raise_for_status.side_effect = requests.HTTPError("503 Server Error")
    with patch("extract.requests.get", return_value=fake_response):
        with pytest.raises(ExtractError, match="Could not download"):
            extract("http://fake.url")


def test_main_logs_a_clear_message_and_exits_when_the_scrape_fails(caplog):
    with patch("main.extract", side_effect=ExtractError("boom")):
        with caplog.at_level(logging.ERROR):
            with pytest.raises(SystemExit) as exc:
                pipeline.main()
    assert exc.value.code == 1
    assert "Scrape failed: boom" in caplog.text