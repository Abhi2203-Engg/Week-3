import streamlit as st
import pandas as pd

st.set_page_config(page_title="EV Vehicle Chatbot", layout="wide")
st.title("⚡ EV Vehicle Chatbot ⚡")

# EV dataset
data = pd.DataFrame({
    "Model": [
        "Tata Nexon EV", "MG ZS EV", "Hyundai Kona Electric", "Mahindra XUV400",
        "BYD Atto 3", "Tata Tiago EV", "Citroen eC3", "Kia EV6",
        "Volvo XC40 Recharge", "BMW i4", "Audi e-tron", "Mercedes EQB"
    ],
    "Battery_kWh": [40.5, 50.3, 39.2, 39.4, 60.4, 24, 29.2, 77.4, 78, 83.9, 95, 70.5],
    "Range_km": [453, 461, 452, 456, 521, 315, 320, 708, 418, 590, 484, 423],
    "Charging_Time_hr": [6.5, 8.5, 6.0, 6.5, 9.0, 5.0, 6.0, 18.0, 10.0, 8.3, 9.0, 8.0],
    "Price_Lakh": [16.5, 23.5, 23.8, 15.9, 33.9, 8.7, 11.5, 60.9, 57.9, 73.9, 100, 74]
})

# Display dataset
st.subheader("Available EVs")
st.dataframe(data, use_container_width=True)

# Chat section
st.subheader("Ask about EVs")
user_input = st.text_input("Example: 'Which EV has the longest range?' or 'Cheapest EV?'")

# Function to answer questions
def answer_question(question):
    question = question.lower()
    
    if "range" in question:
        best = data.loc[data["Range_km"].idxmax()]
        return f"The EV with the longest range is **{best['Model']}** with {best['Range_km']} km."
    
    elif "price" in question or "cheapest" in question:
        cheap = data.loc[data["Price_Lakh"].idxmin()]
        return f"The most affordable EV is **{cheap['Model']}** costing ₹{cheap['Price_Lakh']} lakh."
    
    elif "fast" in question or "charge" in question:
        fast = data.loc[data["Charging_Time_hr"].idxmin()]
        return f"The fastest charging EV is **{fast['Model']}**, which charges in {fast['Charging_Time_hr']} hours."
    
    elif "all" in question or "models" in question:
        return "Available EV models:\n" + ", ".join(data["Model"].tolist())
    
    else:
        return "Sorry, I can answer questions about range, price, or charging time."

# Display answer
if user_input:
    st.write("**🤖 Bot:** " + answer_question(user_input))
