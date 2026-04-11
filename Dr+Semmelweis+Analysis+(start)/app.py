import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.linear_model import LinearRegression

st.title("Dr Semmelweis Handwashing Analysis")

# Load data
monthly = pd.read_csv("monthly_deaths.csv", parse_dates=["date"])

# Create percentage column
monthly["pct_deaths"] = monthly["deaths"] / monthly["births"]

# Show dataset
if st.checkbox("Show Dataset"):
    st.write(monthly.head())

# Split before and after handwashing
handwashing_start = pd.to_datetime("1847-06-01")
before = monthly[monthly["date"] < handwashing_start]
after = monthly[monthly["date"] >= handwashing_start]

# 📊 Plot graph
st.subheader("Death Percentage Over Time")

fig, ax = plt.subplots()
ax.plot(before["date"], before["pct_deaths"], label="Before Handwashing")
ax.plot(after["date"], after["pct_deaths"], label="After Handwashing")
ax.set_xlabel("Date")
ax.set_ylabel("Death Percentage")
ax.legend()

st.pyplot(fig)

# 📌 Insight
st.subheader("Insight")
st.write("The death rate significantly decreased after the introduction of handwashing.")

# =========================
# 🤖 MACHINE LEARNING PART
# =========================

st.subheader("Prediction using Machine Learning")

# Convert date to numeric (days)
monthly["days"] = (monthly["date"] - monthly["date"].min()).dt.days

X = monthly[["days"]]
y = monthly["pct_deaths"]

# Train model
model = LinearRegression()
model.fit(X, y)

# User input for prediction
days_input = st.slider("Select number of days for prediction", 0, 3000, 1000)

prediction = model.predict([[days_input]])

st.write("Predicted Death Rate:", prediction[0])

# =========================
# 📉 Before vs After Avg
# =========================

st.subheader("Before vs After Comparison")

before_avg = before["pct_deaths"].mean()
after_avg = after["pct_deaths"].mean()

st.write("Average Before Handwashing:", before_avg)
st.write("Average After Handwashing:", after_avg)

# =========================
# ✅ Conclusion
# =========================

st.subheader("Conclusion")

st.write("""
This project demonstrates how data analysis and machine learning can be used to identify patterns in healthcare data.
The results clearly show that handwashing significantly reduced death rates, validating Dr. Semmelweis's findings.
""")