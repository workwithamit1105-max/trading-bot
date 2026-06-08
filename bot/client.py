from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .exceptions import BinanceClientError
from .logging_config import logger

class BinanceFuturesClient:
    """
    Client for interacting with the Binance Futures Testnet API.
    Supports a mock simulation mode if API keys are missing or placeholders.
    """
    def __init__(self, api_key: str, api_secret: str):
        self.mock_mode = False
        
        # Check if keys are missing or placeholders
        if not api_key or not api_secret or api_key == "your_api_key_here" or api_secret == "your_api_secret_here":
            self.mock_mode = True
            logger.warning("client | Running in MOCK/SIMULATION mode because valid API keys were not set in .env")
            print("\n*** RUNNING IN MOCK/SIMULATION MODE (No valid API keys found in .env) ***\n")
            return

        try:
            self.client = Client(api_key, api_secret, testnet=True)
            logger.info("Binance Futures client initialized.")
        except Exception as e:
            logger.error(f"client | Failed to initialize Binance client | {{'error': str(e)}}")
            raise BinanceClientError(f"Failed to initialize client: {str(e)}")

    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
        """Places a MARKET order (or simulates one if in mock mode)."""
        if self.mock_mode:
            import random
            logger.info(f"client (MOCK) | Sending order | {{'symbol': '{symbol}', 'side': '{side}', 'type': 'MARKET', 'quantity': {quantity}}}")
            # Simulate a realistic market execution price
            mock_price = round(random.uniform(65000, 68000), 2)
            response = {
                "orderId": random.randint(100000000, 999999999),
                "status": "FILLED",
                "executedQty": str(quantity),
                "avgPrice": str(mock_price)
            }
            logger.info(f"client (MOCK) | Order response | {response}")
            return response

        try:
            logger.info(f"client | Sending order | {{'symbol': '{symbol}', 'side': '{side}', 'type': 'MARKET', 'quantity': {quantity}}}")
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"client | Order response | {response}")
            return self._normalize_response(response)
        except BinanceAPIException as e:
            logger.error(f"client | API error | {{'status_code': {e.status_code}, 'message': '{e.message}'}}")
            raise BinanceClientError(f"Binance API Error: {e.message}")
        except BinanceRequestException as e:
            logger.error(f"client | Network error | {{'error': '{str(e)}'}}")
            raise BinanceClientError(f"Network error while connecting to Binance: {str(e)}")
        except Exception as e:
            logger.error(f"client | Unexpected error | {{'error': '{str(e)}'}}")
            raise BinanceClientError(f"An unexpected error occurred: {str(e)}")

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> dict:
        """Places a LIMIT order (or simulates one if in mock mode)."""
        if self.mock_mode:
            import random
            logger.info(f"client (MOCK) | Sending order | {{'symbol': '{symbol}', 'side': '{side}', 'type': 'LIMIT', 'quantity': {quantity}, 'price': {price}}}")
            response = {
                "orderId": random.randint(100000000, 999999999),
                "status": "NEW",
                "executedQty": "0",
                "avgPrice": "0"
            }
            logger.info(f"client (MOCK) | Order response | {response}")
            return response

        try:
            logger.info(f"client | Sending order | {{'symbol': '{symbol}', 'side': '{side}', 'type': 'LIMIT', 'quantity': {quantity}, 'price': {price}}}")
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logger.info(f"client | Order response | {response}")
            return self._normalize_response(response)
        except BinanceAPIException as e:
            logger.error(f"client | API error | {{'status_code': {e.status_code}, 'message': '{e.message}'}}")
            raise BinanceClientError(f"Binance API Error: {e.message}")
        except BinanceRequestException as e:
            logger.error(f"client | Network error | {{'error': '{str(e)}'}}")
            raise BinanceClientError(f"Network error while connecting to Binance: {str(e)}")
        except Exception as e:
            logger.error(f"client | Unexpected error | {{'error': '{str(e)}'}}")
            raise BinanceClientError(f"An unexpected error occurred: {str(e)}")


    def _normalize_response(self, response: dict) -> dict:
        """Normalizes the response from the Binance API."""
        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty", "0"),
            "avgPrice": response.get("avgPrice", "0")
        }
