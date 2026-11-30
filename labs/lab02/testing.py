import math

def calculate_discount(item_price, quantity, distance):
    return item_price * quantity

def calculate_delivery_fee(sub_total):
    if subtotal >= 200:
        discount = subtotal * 0.15
    elif subtotal >= 100:
        discount = subtotal * 0.10
    elif subtotal >= 50:
        discount = subtotal * 0.05
    else:
        discount = 0
    after_discount = subtotal - discount

    if after_discount >= 80:
        delivery_fee = 0
    elif distance_km <= 5:
        delivery_fee = 5
    else:
        delivery_fee = 5 + (distance_km - 5) * 1.50
    total = after_discount + delivery_fee


# Car 1
discount = calculate_discount(12, 4, 8)
subtotal1 = 
print(f"Order 1: {calculate_delivery_fee(sub_total1)}")
