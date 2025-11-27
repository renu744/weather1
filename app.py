import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🌤 Weather Data Analysis App")
st.write("Analyze temperature, rainfall and seasonal patterns.")

uploaded_file = st.file_uploader("Upload Weather CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, parse_dates=["date"])
    df = df.sort_values("date")

    st.subheader("📌 Dataset Preview")
    st.write(df.head())

    # Date Filters
    min_date = df["date"].min()
    max_date = df["date"].max()

    st.sidebar.header("📅 Date Filters")
    start_date = st.sidebar.date_input("Start Date", min_date)
    end_date = st.sidebar.date_input("End Date", max_date)

    if start_date > end_date:
        st.error("Start date must be before end date.")
    else:
        df_filtered = df[(df["date"] >= pd.to_datetime(start_date)) &
                         (df["date"] <= pd.to_datetime(end_date))]

        st.subheader("📈 Temperature Trend")
        fig, ax = plt.subplots()
        ax.plot(df_filtered["date"], df_filtered["temperature"])
        ax.set_xlabel("Date")
        ax.set_ylabel("Temperature (°C)")
        plt.xticks(rotation=45)
        st.pyplot(fig)

        st.subheader("🌧 Rainfall Trend")
        fig2, ax2 = plt.subplots()
        ax2.plot(df_filtered["date"], df_filtered["rainfall"])
        ax2.set_xlabel("Date")
        ax2.set_ylabel("Rainfall (mm)")
        plt.xticks(rotation=45)
        st.pyplot(fig2)

        # Yearly comparison
        st.subheader("📊 Yearly Average Temperature")
        df["year"] = df["date"].dt.year
        yearly_avg = df.groupby("year")["temperature"].mean()

        fig3, ax3 = plt.subplots()
        ax3.bar(yearly_avg.index, yearly_avg.values)
        ax3.set_xlabel("Year")
        ax3.set_ylabel("Avg Temperature")
        st.pyplot(fig3)

        # Season classification
        def get_season(month):
            if month in [12,1,2]: return "Winter"
            if month in [3,4,5]: return "Spring"
            if month in [6,7,8]: return "Summer"
            if month in [9,10,11]: return "Autumn"

        df["season"] = df["date"].dt.month.apply(get_season)

        st.subheader("🍁 Seasonal Average Temperature")
        seasonal_avg = df.groupby("season")["temperature"].mean()

        fig4, ax4 = plt.subplots()
        ax4.bar(seasonal_avg.index, seasonal_avg.values)
        ax4.set_xlabel("Season")
        ax4.set_ylabel("Avg Temperature")
        st.pyplot(fig4)

