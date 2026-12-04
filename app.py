import streamlit as st

st.set_page_config(
    page_title="Uganda Business AI",
    page_icon="🇺🇬"
)

st.title("🇺🇬 Uganda Business AI")

st.subheader("Your business assistant")

st.write(
    "Welcome to Uganda Business AI. "
    "This application helps Ugandan businesses "
    "understand their sales, expenses and profits."
)

st.header("Business information")

business_name = st.text_input(
    "Enter your business name"
)

location = st.text_input(
    "Where is your business located?",
    "Kampala"
)

st.header("Financial information")

sales = st.number_input(
    "Total sales (UGX)",
    min_value=0
)

cost = st.number_input(
    "Cost of goods (UGX)",
    min_value=0
)

expenses = st.number_input(
    "Operating expenses (UGX)",
    min_value=0
)

if st.button("Calculate my profit"):

    gross_profit = sales - cost
    net_profit = gross_profit - expenses

    st.subheader("Your business report")

    st.write("Business:", business_name)
    st.write("Location:", location)

    st.metric(
        "Gross profit",
        f"UGX {gross_profit:,.0f}"
    )

    st.metric(
        "Net profit",
        f"UGX {net_profit:,.0f}"
    )

    if net_profit > 0:
        st.success("Your business is profitable.")

    elif net_profit == 0:
        st.warning("Your business is breaking even.")

    else:
        st.error("Your business is making a loss.")
