import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Personal Finance Expense Analyzer",
    page_icon="💸",
    layout="wide"
)

st.title("💸 Personal Finance Expense Analyzer")
st.write("Upload your expense CSV and analyze where your money disappeared. Probably food. It is always food.")

CATEGORY_KEYWORDS = {
    "Groceries": ["rewe", "lidl", "aldi", "edeka", "supermarket", "grocery"],
    "Entertainment": ["netflix", "spotify", "cinema", "prime", "youtube"],
    "Transport": ["db", "uber", "taxi", "train", "bus", "bahn"],
    "Shopping": ["amazon", "zalando", "ikea", "purchase"],
    "Food": ["mcdonalds", "kfc", "burger", "restaurant", "cafe"],
    "Bills": ["electricity", "internet", "phone", "bill"],
    "Rent": ["rent", "landlord", "housing"]
}


def categorize_expense(description):
    description = str(description).lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in description:
                return category

    return "Other"


def load_data(uploaded_file):
    df = pd.read_csv(uploaded_file)

    required_columns = {"Date", "Description", "Amount"}

    if not required_columns.issubset(df.columns):
        st.error("CSV must contain Date, Description, and Amount columns.")
        return None

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    df = df.dropna(subset=["Date", "Amount"])

    df["Category"] = df["Description"].apply(categorize_expense)
    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    return df


uploaded_file = st.file_uploader("Upload your expense CSV", type=["csv"])

if uploaded_file:
    df = load_data(uploaded_file)

    if df is not None:
        st.subheader("📄 Uploaded Data")
        st.dataframe(df, use_container_width=True)

        total_spending = df["Amount"].sum()
        average_spending = df["Amount"].mean()
        highest_expense = df["Amount"].max()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Spending", f"€{total_spending:.2f}")
        col2.metric("Average Expense", f"€{average_spending:.2f}")
        col3.metric("Highest Expense", f"€{highest_expense:.2f}")

        st.markdown("---")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            st.subheader("📊 Spending by Category")

            category_spending = (
                df.groupby("Category")["Amount"]
                .sum()
                .sort_values(ascending=False)
            )

            fig1, ax1 = plt.subplots(figsize=(4, 2.5))

            ax1.bar(category_spending.index, category_spending.values)
            ax1.set_xlabel("Category", fontsize=8)
            ax1.set_ylabel("Amount (€)", fontsize=8)
            ax1.set_title("Total Spending by Category", fontsize=10)

            ax1.tick_params(axis="x", rotation=45, labelsize=7)
            ax1.tick_params(axis="y", labelsize=7)

            plt.tight_layout()

            st.pyplot(fig1, use_container_width=False)

        with chart_col2:
            st.subheader("📈 Monthly Spending Trend")

            monthly_spending = df.groupby("Month")["Amount"].sum()

            fig2, ax2 = plt.subplots(figsize=(4, 2.5))

            ax2.plot(
                monthly_spending.index,
                monthly_spending.values,
                marker="o"
            )

            ax2.set_xlabel("Month", fontsize=8)
            ax2.set_ylabel("Amount (€)", fontsize=8)
            ax2.set_title("Monthly Spending Trend", fontsize=10)

            ax2.tick_params(axis="x", rotation=45, labelsize=7)
            ax2.tick_params(axis="y", labelsize=7)

            plt.tight_layout()

            st.pyplot(fig2, use_container_width=False)

        st.markdown("---")

        st.subheader("🏪 Top Merchants / Descriptions")

        top_merchants = (
            df.groupby("Description")["Amount"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        top_merchants.columns = ["Description", "Total Amount (€)"]

        st.dataframe(top_merchants, use_container_width=True)

        st.subheader("💾 Download Cleaned Data")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download analyzed CSV",
            data=csv,
            file_name="analyzed_expenses.csv",
            mime="text/csv"
        )

else:
    st.info("Upload a CSV file or use the sample_expenses.csv file.")