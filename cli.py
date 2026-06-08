import argparse
import sys
from dotenv import load_dotenv
from bot.orders import execute_order

def prompt_missing_args(args):
    """Bonus Feature: Interactively prompt for missing arguments."""
    if not args.symbol:
        args.symbol = input("Enter Symbol: ")
    if not args.side:
        args.side = input("Enter Side: ")
    if not args.type:
        args.type = input("Enter Order Type: ")
    if not args.quantity:
        args.quantity = input("Enter Quantity: ")
        
    if args.type.strip().upper() == "LIMIT" and not args.price:
        args.price = input("Enter Price: ")

    return args

def print_summary(args):
    print("\n=========================")
    print("ORDER REQUEST SUMMARY")
    print("=====================")
    print(f"Symbol: {args.symbol.upper() if args.symbol else ''}")
    print(f"Side: {args.side.upper() if args.side else ''}")
    print(f"Type: {args.type.upper() if args.type else ''}")
    print(f"Quantity: {args.quantity}")
    if args.type and args.type.strip().upper() == "LIMIT":
        print(f"Price: {args.price}")
    print()

def main():
    # Load environment variables
    load_dotenv()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, help="BUY or SELL")
    parser.add_argument("--type", type=str, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=str, help="Order quantity")
    parser.add_argument("--price", type=str, help="Order price (required for LIMIT orders)")

    # Parse known args so we can prompt for missing ones without errors
    args, _ = parser.parse_known_args()

    # Interactively ask for missing args (Bonus Feature)
    args = prompt_missing_args(args)

    print_summary(args)

    result = execute_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    if result.get("success"):
        data = result["data"]
        print("=========================")
        print("ORDER RESPONSE")
        print("==============")
        print(f"Order ID: {data.get('orderId')}")
        print(f"Status: {data.get('status')}")
        print(f"Executed Qty: {data.get('executedQty')}")
        print(f"Average Price: {data.get('avgPrice')}")
        print("\nSUCCESS: Order placed successfully\n")
    else:
        print(f"\nFAILED: {result.get('error')}\n")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
