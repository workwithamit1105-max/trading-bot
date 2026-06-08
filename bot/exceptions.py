class ValidationError(Exception):
    """Exception raised for validation errors in user input."""
    pass

class BinanceClientError(Exception):
    """Exception raised for Binance API and network related errors."""
    pass
