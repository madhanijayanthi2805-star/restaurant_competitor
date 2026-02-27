import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Page Configuration
# -----------------------------
st.set_page_config(
    page_title="SmartServe AI",
    page_icon="🍽️",
    layout="wide"
)

# -----------------------------
# 2️⃣ Title Section
# -----------------------------
st.markdown("""
# 🍽️ SmartServe AI  
### Real-Time Competitor Price Intelligence Dashboard
""")
st.markdown("---")

# -----------------------------
# 3️⃣ Load Data
# -----------------------------
df = pd.read_csv("competitor_prices.csv")

# -----------------------------
# 4️⃣ Sidebar Inputs
# -----------------------------
st.sidebar.header("📌 Enter Your Pricing Details")

dish = st.sidebar.selectbox("Select Dish", df["dish"].unique())
your_price = st.sidebar.number_input("Enter Your Current Price", min_value=0)
cost_price = st.sidebar.number_input("Enter Cost Price", min_value=0)

# -----------------------------
# 5️⃣ Filter Data for Selected Dish
# -----------------------------
dish_df = df[df["dish"] == dish]

avg_price = dish_df["price"].mean()
min_price = dish_df["price"].min()
max_price = dish_df["price"].max()

recommended_price = avg_price

# -----------------------------
# 6️⃣ Dashboard Metrics
# -----------------------------
st.markdown("## 📊 Market Insights")

col1, col2, col3 = st.columns(3)

col1.metric("📊 Avg Market Price", round(avg_price, 2))
col2.metric("📈 Max Price", max_price)
col3.metric("📉 Min Price", min_price)

# -----------------------------
# 7️⃣ AI Recommendation
# -----------------------------
st.markdown("## 🤖 AI Recommendation")

st.success(f"Recommended Selling Price: ₹ {round(recommended_price,2)}")

# -----------------------------
# 8️⃣ Market Status Indicator
# -----------------------------
if your_price > 0:
    if recommended_price > your_price:
        st.info("📈 Market Trend: You can increase price slightly.")
    elif recommended_price < your_price:
        st.warning("📉 Market Trend: Consider reducing price.")
    else:
        st.success("✅ Your pricing is competitive.")

# -----------------------------
# 9️⃣ Business Impact Analysis
# -----------------------------
st.markdown("## 💰 Business Impact Analysis")

if cost_price > 0:
    expected_profit = recommended_price - cost_price
    st.success(f"Expected Profit per Dish: ₹ {round(expected_profit,2)}")

# -----------------------------
# 🔟 Price Trend Graph
# -----------------------------
st.markdown("## 📈 Price Trend Analysis")

fig, ax = plt.subplots(figsize=(8,4))

for r in dish_df["restaurant"].unique():
    temp = dish_df[dish_df["restaurant"] == r]
    ax.plot(temp["date"], temp["price"], marker='o', label=r)

ax.legend()
ax.set_title(f"{dish} Price Trend Over Time")
ax.set_xlabel("Date")
ax.set_ylabel("Price")
plt.xticks(rotation=45)

st.pyplot(fig)

# -----------------------------
# 1️⃣1️⃣ Price Volatility Index
# -----------------------------
st.markdown("## 📊 Price Volatility Index")

volatility = dish_df["price"].std()
st.write("Market Volatility Score:", round(volatility,2))

if volatility > 40:
    st.warning("⚠ Highly Competitive Market")
else:
    st.success("Stable Market")