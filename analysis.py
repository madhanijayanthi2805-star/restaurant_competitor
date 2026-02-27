import pandas as pd

df = pd.read_csv("competitor_prices.csv")

def analyze_dish(dish_name):
    dish_df = df[df["dish"] == dish_name]
    avg_price = dish_df["price"].mean()
    max_price = dish_df["price"].max()
    min_price = dish_df["price"].min()
    return avg_price, max_price, min_price