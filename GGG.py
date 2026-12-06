import json

orders = [
    {
        "customer": "Anna",
        "items": [
            {"product": "Laptop", "price": 1200, "quantity": 1},
            {"product": "Mouse", "price": 50, "quantity": 2}
        ]
    },
    {
        "customer": "John",
        "items": [
            {"product": "Keyboard", "price": 80, "quantity": 1},
            {"product": "Monitor", "price": 300, "quantity": 2}
        ]
    },
    {
        "customer": "Anna",
        "items": [
            {"product": "Headphones", "price": 100, "quantity": 1}
        ]
    },
    {
        "customer": "Kate",
        "items": [
            {"product": "Laptop", "price": 1200, "quantity": 1},
            {"product": "Keyboard", "price": 80, "quantity": 1}
        ]
    }
]

def group_orders(orders):
    group_customer = {}
    for order in orders:
        if order['customer'] not in group_customer:
            group_customer[order['customer']] = [order['items']]
        else:
            group_customer[order['customer']].append(order['items'])
    return group_customer

def calculate_customer_statistics(group_customer):
    new_dict = {}
    for name in group_customer:
        quantity_max = 0
        price_max = 0
        for order_items in group_customer[name]:
            for item in order_items:
                price_max += item['price'] * item['quantity']
                quantity_max += item['quantity']
        new_dict[name] = {
            'total': price_max,
            'items_count': quantity_max
            }
    return new_dict
                    
def get_order_statistics(orders):
    result = group_orders(orders)
    return calculate_customer_statistics(result)


grouped_orders = group_orders(orders)
n = calculate_customer_statistics(grouped_orders)
print(json.dumps(n, indent=2))