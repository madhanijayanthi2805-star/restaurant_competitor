from analysis import analyze_dish

def recommend_price(dish_name, your_price):
    avg_price, max_price, min_price = analyze_dish(dish_name)

    if your_price > avg_price:
        return round(avg_price * 0.98, 2)   # reduce slightly
    elif your_price < min_price:
        return round(min_price * 1.02, 2)  # increase slightly
    else:
        return your_price