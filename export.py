MIN_TOTAL = 100

def orders_to_export(orders):
    return [o for o in orders if o.total > MIN_TOTAL and o.status == "paid"]
