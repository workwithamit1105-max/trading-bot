import os
from .client import BinanceFuturesClient
from .validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from .exceptions import ValidationError, BinanceClientError
from .logging_config import logger

def execute_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
    """
    Business logic layer: validates input and coordinates with the client to place the order.
    Returns a dict with 'success', 'data', and 'error' keys.
    """
    try:
        # Validate inputs
        val_symbol = validate_symbol(symbol)
        val_side = validate_side(side)
        val_type = validate_order_type(order_type)
        val_quantity = validate_quantity(quantity)
        val_price = validate_price(price, val_type)

        # Initialize Client
        api_key = os.environ.get("API_KEY")
        api_secret = os.environ.get("API_SECRET")
        client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)

        # Execute order
        if val_type == "MARKET":
            result = client.place_market_order(val_symbol, val_side, val_quantity)
        else:  # LIMIT
            result = client.place_limit_order(val_symbol, val_side, val_quantity, val_price)
            
        return {"success": True, "data": result}

    except ValidationError as e:
        logger.error(f"orders | Validation error | {{'error': '{str(e)}'}}")
        return {"success": False, "error": str(e)}
    except BinanceClientError as e:
        # Already logged in the client layer
        return {"success": False, "error": str(e)}
    except Exception as e:
        logger.error(f"orders | Unexpected error | {{'error': '{str(e)}'}}")
        return {"success": False, "error": "An unexpected error occurred. Please check the logs."}
