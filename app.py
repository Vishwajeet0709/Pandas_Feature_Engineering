import streamlit as st
import numpy as np
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Countries Data Analysis", layout="wide")

# Title
st.title("🌍 Countries Dataset Analysis Dashboard")
st.markdown("Analyze countries data using Pandas and Streamlit")

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("Countries.csv")

try:
    df = load_data()

    # Sidebar
    st.sidebar.header("Dataset Information")
    st.sidebar.write(f"Rows: {df.shape[0]}")
    st.sidebar.write(f"Columns: {df.shape[1]}")

    # Dataset Preview
    st.subheader("📌 Dataset Preview")
    st.dataframe(df.head())

    # Question 1
    st.subheader("1️⃣ Country with Highest Population")
    q1 = df[df['population'] == df['population'].max()][['country', 'population']]
    st.dataframe(q1)

    # Question 2
    st.subheader("2️⃣ Capital of Country with Highest Population")
    q2 = df[df['population'] == df['population'].max()][['country', 'population', 'capital_city']]
    st.dataframe(q2)

    # Question 3
    st.subheader("3️⃣ Country with Least Population")
    q3 = df[df['population'] == df['population'].min()][['country', 'population']]
    st.dataframe(q3)

    # Question 4
    st.subheader("4️⃣ Capital of Country with Least Population")
    q4 = df[df['population'] == df['population'].min()][['country', 'population', 'capital_city']]
    st.dataframe(q4)

    # Question 5
    st.subheader("5️⃣ Top 5 Countries with Highest Democracy Score")
    q5 = df.sort_values(by='democracy_score', ascending=False).head()[['country', 'democracy_score']]
    st.dataframe(q5)

    # Question 6
    st.subheader("6️⃣ Total Number of Regions")
    q6 = df['region'].nunique()
    st.metric(label="Total Regions", value=q6)

    # Question 7
    st.subheader("7️⃣ Countries in Eastern Europe")
    q7 = df[df['region'] == 'Eastern Europe'][['country']]
    st.dataframe(q7)
    st.write(f"Total Countries: {len(q7)}")

    # Question 8
    st.subheader("8️⃣ Political Leader of 2nd Highest Populated Country")
    second_highest = df['population'].nlargest(2).iloc[1]
    q8 = df[df['population'] == second_highest][['country', 'political_leader']]
    st.dataframe(q8)

    # Question 9
    st.subheader("9️⃣ Countries with Unknown Political Leaders")
    q9 = df[df['political_leader'].isna()][['country']]
    st.dataframe(q9)
    st.write(f"Total Countries: {len(q9)}")

    # Question 10
    st.subheader("🔟 Countries Having 'Republic' in Full Name")
    republic_count = df['country_long'].str.lower().str.contains('republic', na=False).sum()
    st.metric(label="Countries with Republic", value=int(republic_count))

    # Question 11
    st.subheader("1️⃣1️⃣ African Country with Highest Population")
    africa_df = df[df['continent'] == 'Africa']
    q11 = africa_df[africa_df['population'] == africa_df['population'].max()][['country', 'population']]
    st.dataframe(q11)

    # Charts Section
    st.subheader("📊 Population Chart - Top 10 Countries")
    top10 = df.sort_values(by='population', ascending=False).head(10)
    st.bar_chart(top10.set_index('country')['population'])

    st.subheader("📈 Democracy Score Chart - Top 10 Countries")
    demo_top10 = df.sort_values(by='democracy_score', ascending=False).head(10)
    st.bar_chart(demo_top10.set_index('country')['democracy_score'])

except FileNotFoundError:
    st.error("Countries.csv file not found. Please keep Countries.csv in the same folder as app.py")



