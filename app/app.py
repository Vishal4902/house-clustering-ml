import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from preprocess import load_data, scale_data
from clustering import predict_cluster

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data", "housing.csv")

df = load_data(data_path)

st.set_page_config(
    page_title="House Clustering ML",
    page_icon="🏠",
    layout="wide"
)

# Title

st.title("🏠 House Clustering Dashboard")
st.markdown("### Machine Learning based House Segmentation")

# Sidebar

st.sidebar.title("⚙ Controls")

income = st.sidebar.slider("Median Income", 0.0, 15.0, 3.0)
age = st.sidebar.slider("House Age", 1, 60, 20)
rooms = st.sidebar.slider("Total Rooms", 100, 10000, 2000)
population = st.sidebar.slider("Population", 100, 5000, 1000)

predict = st.sidebar.button("Predict Cluster")

# Dataset preview

st.subheader("📂 Dataset Preview")

st.dataframe(df.head())

# Metrics

col1, col2, col3 = st.columns(3)

col1.metric("Total Houses", len(df))
col2.metric("Avg Income", round(df["median_income"].mean(),2))
col3.metric("Avg House Age", round(df["housing_median_age"].mean(),2))

# Visualization section

st.subheader("📊 Interactive Visualizations")

col1, col2 = st.columns(2)

with col1:

    fig = px.scatter(
        df,
        x="median_income",
        y="total_rooms",
        color="housing_median_age",
        size="population",
        title="Income vs Rooms"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig2 = px.histogram(
        df,
        x="housing_median_age",
        nbins=30,
        title="House Age Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Correlation heatmap

st.subheader("📉 Correlation Heatmap")

numeric_df = df.select_dtypes(include=['float64','int64'])
corr = numeric_df.corr()

fig, ax = plt.subplots()

sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)

st.pyplot(fig)

# Prediction section

st.subheader("🔎 House Cluster Prediction")

if predict:

    cluster = predict_cluster([income, age, rooms, population])

    st.success(f"🏠 This house belongs to Cluster {cluster}")

    if cluster == 0:
        st.info("Cluster 0: Affordable housing areas")

    elif cluster == 1:
        st.info("Cluster 1: Medium income residential areas")

    elif cluster == 2:
        st.info("Cluster 2: High income housing")

    else:
        st.info("Cluster 3: Dense population areas")