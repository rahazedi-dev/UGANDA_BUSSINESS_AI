
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Uganda Business AI",
    page_icon="🇺🇬"
)

st.title("🇺🇬 Uganda Business AI")
st.subheader("Your AI Business Assistant")

st.write("Ask me anything about your business.")

business = st.text_input(
    "Business name",
    "Kampala Shop"
)

sales = st.number_input(
    "Total sales (UGX)",
    min_value=0,
    value=5000000
)

cost = st.number_input(
    "Cost of goods (UGX)",
    min_value=0,
    value=3000000
)

expenses = st.number_input(
    "Operating expenses (UGX)",
    min_value=0,
    value=1000000
)

profit = sales - cost - expenses

st.metric("Net profit", f"UGX {profit:,.0f}")

st.divider()

st.header("🤖 Ask your AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask your business question")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    try:
        api_key = st.secrets["GOOGLE_API_KEY"]

        client = genai.Client(api_key=api_key)

        prompt = f"""
        You are Uganda Business AI.

        Help businesses in Uganda.

        Business: {business}
        Sales: UGX {sales:,.0f}
        Cost: UGX {cost:,.0f}
        Expenses: UGX {expenses:,.0f}
        Net profit: UGX {profit:,.0f}

        Answer this question:
        {question}

        Give clear, practical business advice.
        Use UGX currency.
        Never invent Ugandan tax rules or supplier prices.
        """

        with st.spinner("AI is thinking..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

        answer = response.text

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception:
        st.error(
            "AI connection failed. Check your API key "
            "and Gemini API access."
        )

