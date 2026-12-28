from src.ingest.prices import get_sp500_tickers


def test_sp500_list_has_about_500_tickers():
    tickers = get_sp500_tickers()
    assert 490 <= len(tickers) <= 510
    assert "AAPL" in tickers
