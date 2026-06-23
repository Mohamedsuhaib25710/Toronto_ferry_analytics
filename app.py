import streamlit as st

st.set_page_config(page_title="Toronto Ferry Analytics", layout="wide")

st.title("🚢 Toronto Island Ferry Analytics Dashboard")

st.markdown("### Executive KPIs")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Ticket Sales", "12,972,051")

with col2:
    st.metric("Total Ticket Redemptions", "12,785,293")

with col3:
    st.metric("Sales-Redemption Correlation", "0.918")

st.divider()

st.header("Project Overview")

st.write("""
This dashboard presents insights from the Toronto Island Ferry Ticket
Sales and Redemption Analytics project. The analysis identifies peak
hours, seasonal trends, weekend demand patterns, and relationships
between ticket sales and ticket redemption activity.
""")


st.header("Key Findings")

st.write("""
• Total Ticket Sales: 12,972,051

• Total Ticket Redemptions: 12,785,293

• Peak Activity Hour: 12 PM

• Highest Sales Month: August

• Highest Sales Day: Saturday

• Weekend demand is significantly higher than weekdays

• Strong positive correlation (0.918) between sales and redemption counts
""")
st.header("Business Recommendations")

st.write("""
1. Increase ferry frequency during weekends to handle higher passenger demand.

2. Allocate additional staff between 11 AM and 2 PM, the busiest period of the day.

3. Prepare additional ferry resources during August, the highest-demand month.

4. Use ticket sales data as an indicator for forecasting redemption demand.

5. Optimize operational schedules based on hourly and seasonal demand patterns.
""")
st.header("Visual Analytics")

st.image("charts/sales_month.png",
         caption="Sales by Month")

st.image("charts/redemption_month.png",
         caption="Redemption by Month")

st.image("charts/hourly_comparison.png",
         caption="Sales vs Redemption by Hour")

st.image("charts/weekend_weekday.png",
         caption="Weekend vs Weekday Sales")
st.success("Research Paper ✅ | Executive Summary ✅ | Dashboard In Progress  ✅ ")