purchases = [
    {"item": "apple", 
    "category": "fruit", 
    "price": 1.2, 
    "quantity": 10},
    {"item": "banana", 
     "category": "fruit", 
     "price": 0.5, 
     "quantity": 5},
    {"item": "milk", 
     "category": "dairy", 
     "price": 1.5, 
     "quantity": 2},
    {"item": "bread", 
     "category": "bakery", 
     "price": 2.0, 
     "quantity": 3},
]

def total_revenue(purchases):
    sum = 0
    for i in purchases:
        sum += i['price'] * i['quantity']
    return f'Общая выручка: {sum}'

def items_by_category(purchases):
    from collections import defaultdict
    result = defaultdict(list)

    for i in purchases:
        result[i['category']].append(i['item'])

    return f'Товары по категориям: {dict(result)}'

def expensive_purchases(purchases, min_price):
    result = []
    for i in purchases:
        if i['price'] >= min_price:
            result.append(i)

    return f'Покупки дороже {min_price}: {result}'

def average_price_by_category(purchases):
    from statistics import mean
    from collections import defaultdict

    prices = defaultdict(list)

    for i in purchases:
        prices[i['category']].append(i['price'])
    
    result = {category: mean(price_list) for category, price_list in prices.items()}
    
    return f'Средняя цена по категориям: {result}'


def most_frequent_category(purchases):
    from collections import defaultdict

    quants = defaultdict(int)

    for i in purchases:
        quants[i['category']] += i['quantity']
    
    result = max(quants, key=quants.get)

    return f'Категория с наибольшим количеством проданных товаров: {result}'

print(total_revenue(purchases))
print(items_by_category(purchases))
print(expensive_purchases(purchases, min_price=1.0))
print(average_price_by_category(purchases))
print(most_frequent_category(purchases))