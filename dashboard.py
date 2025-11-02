import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Import your own helper functions
from app import clean_data, plot_chart, train_linear_regression, load_data

st.set_page_config(page_title="Data Analytics Dashboard", layout="wide")

# Title
st.title("📊 Data Analytics Dashboard")
st.write("Upload your dataset and explore insights interactively!")

# File uploader
uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.success("File uploaded successfully!")
    st.dataframe(df.head())

    # Sidebar options
    st.sidebar.header("Menu")
    choice = st.sidebar.radio(
        "Choose an operation:",
        ["View Data", "Clean Data", "Statistical Summary", "Visualize Data", "Prediction"]
    )

    # 1️⃣ View Data
    if choice == "View Data":
        st.subheader("📄 Dataset Preview")
        st.dataframe(df)

    # 2️⃣ Clean Data
    elif choice == "Clean Data":
        st.subheader("🧹 Data Cleaning")
        if st.button("Clean Dataset"):
            df = clean_data(df)
            st.success("Data cleaned successfully!")
            st.dataframe(df.head())

    # 3️⃣ Statistical Summary
    elif choice == "Statistical Summary":
        st.subheader("📈 Statistical Summary")
        st.write(df.describe())
        st.write("Mean values:")
        st.write(df.mean(numeric_only=True))
        st.write("Median values:")
        st.write(df.median(numeric_only=True))
        st.write("Standard Deviation:")
        st.write(df.std(numeric_only=True))

    # 4️⃣ Visualize Data
    elif choice == "Visualize Data":
        st.subheader("🎨 Visualization")
        plot_chart(df)

    # 5️⃣ Prediction
    elif choice == "Prediction":
        st.subheader("🔮 Linear Regression Prediction")
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        x_cols = st.multiselect("Select feature columns (X)", numeric_cols)
        y_col = st.selectbox("Select target column (Y)", numeric_cols)

        if st.button("Train Model"):
            if len(x_cols) == 0 or y_col is None:
                st.error("Please select both features and target column.")
            else:
                mse = train_linear_regression(df, x_cols, y_col)
                st.success(f"Model trained successfully! Mean Squared Error: {mse:.4f}")

else:
    st.warning("Please upload a dataset to begin.")
