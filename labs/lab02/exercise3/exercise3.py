def get_rate_per_kg(destination):
    rate = 0.0
    if destination == "Domestic":
        rate = 5.0
    else:
        rate = 15.0
    return rate


def get_express_charge(is_express):
    charge = 0.0
    if is_express:
        charge = 10.0
    return charge

def calculate_shipping_quote(weight, destination, is_express):
    total = 0.0
    rate = get_rate_per_kg(destination)
    express_charge = get_express_charge(is_express)
    total = (weight * rate) + express_charge
    return total

cost = calculate_shipping_quote(2, "international", True)
print (f"Total cost: RM{cost:.2f}")