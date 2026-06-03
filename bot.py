from bot.orders import market_order, limit_order
from bot.validators import validate_side, validate_order_type

symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()
side = input("Enter Side (BUY/SELL): ").upper()
order_type = input("Enter Order Type (MARKET/LIMIT): ").upper()
quantity = float(input("Enter Quantity: "))

if not validate_side(side):
    print("Invalid Side")
    exit()

if not validate_order_type(order_type):
    print("Invalid Order Type")
    exit()

if order_type == "MARKET":
    try:
        result = market_order(symbol, side, quantity)

        print("\n===== ORDER RESPONSE =====")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
        print("Symbol:", result.get("symbol"))

    except Exception as e:
        print("Order Failed:", e)

else:
    price = float(input("Enter Limit Price: "))

    try:
        result = limit_order(symbol, side, quantity, price)

        print("\n===== ORDER RESPONSE =====")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
        print("Symbol:", result.get("symbol"))

    except Exception as e:
        print("Order Failed:", e)