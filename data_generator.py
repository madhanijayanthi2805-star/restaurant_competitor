import pandas as pd
import random
from datetime import datetime, timedelta

restaurants = ["Spice Hub", "Food Palace", "Biryani House"]
dishes = ["Biryani", "Pizza", "Burger"]

data = []
start_date = datetime(2026, 2, 1)

for i in range(15):
    date = start_date + timedelta(days=i)
    for r in restaurants:
        for d in dishes:
            price = random.randint(150, 300)
            data.append([date.strftime("%Y-%m-%d"), r, d, price])

df = pd.DataFrame(data, columns=["date", "restaurant", "dish", "price"])
df.to_csv("competitor_prices.csv", index=False)

print("Data Generated Successfully!")