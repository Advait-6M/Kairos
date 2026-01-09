from typing import Optional
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOrdersRequest
from alpaca.common.exceptions import APIError
from app.config import settings
from app.logger import logger
from app.exceptions import AlpacaConnectionError

class AlpacaBroker:
    """
    Thread-safe wrapper for the Alpaca Trading API.

    This class handles authentication, order management, and account status
    retrieval with granular error handling.
    """

    def __init__(self):
        """
        Initializes the Alpaca Trading Client.

        Raises
        ------
        AlpacaConnectionError
            If credentials are missing or connection fails.
        """
        try:
            self.client = TradingClient(
                api_key=settings.ALPACA_API_KEY,
                secret_key=settings.ALPACA_SECRET_KEY,
                paper=settings.ALPACA_PAPER
            )
            logger.info("alpaca_initialized", paper_mode=settings.ALPACA_PAPER)
        except Exception as e:
            logger.error("alpaca_init_failed", error=str(e))
            raise AlpacaConnectionError(f"Failed to initialize Alpaca: {str(e)}")

    def get_account_status(self) -> dict:
        """
        Retrieves the current account information.

        Returns
        -------
        dict
            A dictionary containing buying power, equity, and other metrics.

        Raises
        ------
        AlpacaConnectionError
            If the API request fails.
        """
        try:
            account = self.client.get_account()
            return {
                "equity": float(account.equity),
                "buying_power": float(account.buying_power),
                "cash": float(account.cash),
                "currency": account.currency,
            }
        except APIError as e:
            logger.error("alpaca_account_error", error=str(e))
            raise AlpacaConnectionError(f"Alpaca API error: {str(e)}")
        except Exception as e:
            logger.error("alpaca_unknown_error", error=str(e))
            raise AlpacaConnectionError(f"Unknown broker error: {str(e)}")

    def is_market_open(self) -> bool:
        """
        Checks if the US market is currently open.

        Returns
        -------
        bool
            True if open, False otherwise.
        """
        try:
            clock = self.client.get_clock()
            return clock.is_open
        except Exception as e:
            logger.warning("alpaca_clock_failed", error=str(e))
            return False

