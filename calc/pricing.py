def add_tax(price, rate=0.18):
    return round(price * (1 + rate), 2)
def apply_discount(price, percent):
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)


def add_shipping(price, fee=50):
    if fee < 0:
        raise ValueError("fee must not be negative")
    return price + fee
def free_shipping(price, threshold=1000):
    return price >= threshold
