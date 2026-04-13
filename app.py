import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(page_title="Data + Probability Analyzer", layout="wide")

st.title("📊 Data + Probability Analyzer")

# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # -----------------------------
    # DATA INFO
    # -----------------------------
    st.subheader("Dataset Info")
    st.write("Shape:", df.shape)
    st.write("Columns:", df.columns.tolist())
    st.write("Missing Values:")
    st.write(df.isnull().sum())

    # Handle missing values
    option = st.selectbox("Handle Missing Values", ["None", "Drop", "Fill Mean"])

    if option == "Drop":
        df = df.dropna()
    elif option == "Fill Mean":
        df = df.fillna(df.mean(numeric_only=True))

    # Select columns
    selected_cols = st.multiselect("Select Columns", df.columns, default=df.columns)

    df = df[selected_cols]

    # -----------------------------
    # STATISTICS
    # -----------------------------
    st.subheader("📈 Statistics")

    st.write("Mean")
    st.write(df.mean(numeric_only=True))

    st.write("Median")
    st.write(df.median(numeric_only=True))

    st.write("Standard Deviation")
    st.write(df.std(numeric_only=True))

    st.write("Min / Max")
    st.write(df.describe())

    # -----------------------------
    # VISUALIZATION
    # -----------------------------
    st.subheader("📊 Visualizations")

    col = st.selectbox("Select column for histogram", df.select_dtypes(include=np.number).columns)

    fig = px.histogram(df, x=col)
    st.plotly_chart(fig)

    # Box plot
    fig2 = px.box(df, y=col)
    st.plotly_chart(fig2)

    # Correlation heatmap
    st.subheader("Correlation Heatmap")
    corr = df.corr(numeric_only=True)

    fig3, ax = plt.subplots()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig3)

    # -----------------------------
    # PROBABILITY
    # -----------------------------
    st.subheader("🎲 Probability Calculator")

    prob_col = st.selectbox("Select column", df.columns)

    value = st.text_input("Enter value to calculate probability")

    if value:
        total = len(df)
        count = len(df[df[prob_col].astype(str) == value])
        probability = count / total

        st.write(f"Probability of {value}:", probability)

    # -----------------------------
    # SIMULATION
    # -----------------------------
    st.subheader("🎯 Simulation")

    sim_type = st.selectbox("Choose Simulation", ["Coin Toss", "Dice Roll"])

    trials = st.slider("Number of Trials", 10, 1000, 100)

    if st.button("Run Simulation"):
        if sim_type == "Coin Toss":
            result = np.random.choice(["H", "T"], trials)
        else:
            result = np.random.randint(1, 7, trials)

        sim_df = pd.DataFrame(result, columns=["Result"])

        st.write(sim_df["Result"].value_counts())

        fig4 = px.histogram(sim_df, x="Result")
        st.plotly_chart(fig4)