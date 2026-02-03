from binance.client import Client
from bot.logging_config import logger
import time

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        try:
            self.client = Client(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True
            )

            self.client.FUTURES_URL = "https://testnet.binancefuture.com"

            server_time = self.client.get_server_time()
            local_time = int(time.time() * 1000)
            self.client.timestamp_offset = server_time["serverTime"] - local_time

            logger.info("Binance Futures Testnet client initialized with time sync")

        except Exception as e:
            logger.error(f"Failed to initialize Binance client: {e}")
            raise

    def get_client(self):
        return self.client
