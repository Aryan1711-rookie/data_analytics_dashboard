import matplotlib.pyplot as plt
import streamlit as st

def plot_chart(df):
    chart_type = st.selectbox("Choose chart type", ["Bar", "Pie", "Histogram"])
    column = st.selectbox("Select column", df.columns)

    fig, ax = plt.subplots()
    if chart_type == "Bar":
        df[column].value_counts().plot(kind='bar', ax=ax)
    elif chart_type == "Pie":
        df[column].value_counts().plot(kind='pie', ax=ax, autopct='%1.1f%%')
    elif chart_type == "Histogram":
        df[column].plot(kind='hist', ax=ax)
    st.pyplot(fig)
