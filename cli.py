import argparse
from bot.client import BinanceClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_inputs
from bot.logging_config import logger

API_KEY = "PUT_TESTNET_API_KEY"
API_SECRET = "PUT_TESTNET_SECRET_KEY"


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_inputs(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        client = BinanceClient(API_KEY, API_SECRET).get_client()

        print("\n Order Request Summary")
        print(vars(args))

        if args.type == "MARKET":
            order = place_market_order(
                client, args.symbol, args.side, args.quantity
            )
        else:
            order = place_limit_order(
                client, args.symbol, args.side, args.quantity, args.price
            )

        print("\n Order Successful")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice', 'N/A')}")

    except Exception as e:
        logger.error(f"Execution failed: {e}")
        print(f"\n Order Failed: {e}")


if __name__ == "__main__":
    main()
