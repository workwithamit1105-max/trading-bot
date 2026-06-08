from .exceptions import ValidationError

def validate_symbol(symbol: str) -> str:
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string.")
    if not symbol.strip():
        raise ValidationError("Symbol cannot be empty or just whitespace.")
    return symbol.strip().upper()

def validate_side(side: str) -> str:
    valid_sides = ["BUY", "SELL"]
    if not side or not isinstance(side, str):
        raise ValidationError("Side must be a string.")
    
    side = side.strip().upper()
    if side not in valid_sides:
        raise ValidationError(f"Invalid side '{side}'. Must be one of {valid_sides}.")
    return side

def validate_order_type(order_type: str) -> str:
    valid_types = ["MARKET", "LIMIT"]
    if not order_type or not isinstance(order_type, str):
        raise ValidationError("Order type must be a string.")
        
    order_type = order_type.strip().upper()
    if order_type not in valid_types:
        raise ValidationError(f"Invalid order type '{order_type}'. Must be one of {valid_types}.")
    return order_type

def validate_quantity(quantity: float) -> float:
    try:
        qty = float(quantity)
    except (ValueError, TypeError):
        raise ValidationError(f"Quantity must be a numeric value, got: '{quantity}'")
        
    if qty <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got: {qty}")
    return qty

def validate_price(price: float, order_type: str) -> float:
    if order_type != "LIMIT":
        return 0.0
        
    if price is None:
        raise ValidationError("Price is required for LIMIT orders.")
        
    try:
        prc = float(price)
    except (ValueError, TypeError):
        raise ValidationError(f"Price must be a numeric value, got: '{price}'")
        
    if prc <= 0:
        raise ValidationError(f"Price must be greater than 0 for LIMIT orders, got: {prc}")
    return prc
