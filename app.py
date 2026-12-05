
import streamlit as st
from google import genai

# PAGE SETTINGS
st.set_page_config(
    page_title="Uganda Business AI",
    page_icon="🇺🇬",
    layout="wide"
)

# TITLE
st.title("🇺🇬 Uganda Business AI")
st.subheader("Your AI Business Assistant")

st.write(
    "Manage your business finances and get practical business advice."
)

# BUSINESS INFORMATION
st.header("📊 Your Business")

business = st.text_input("Business name", "Kampala Shop")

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

# CALCULATIONS
gross_profit = sales - cost
net_profit = gross_profit - expenses

gross_margin = (gross_profit / sales * 100) if sales else 0
net_margin = (net_profit / sales * 100) if sales else 0

st.divider()
st.header("💰 Financial Results")

col1, col2, col3 = st.columns(3)

col1.metric("Gross profit", f"UGX {gross_profit:,.0f}")
col2.metric("Net profit", f"UGX {net_profit:,.0f}")
col3.metric("Net profit margin", f"{net_margin:.1f}%")

st.write(f"**Gross profit margin:** {gross_margin:.1f}%")

if net_profit < 0:
    st.error("Your business is making a loss based on these figures.")
elif net_profit == 0:
    st.warning("Your business is breaking even.")
else:
    st.success("Your business is making a profit based on these figures.")

# AI ASSISTANT
st.divider()
st.header("🤖 Ask Uganda Business AI")

st.write("Ask questions about sales, expenses, marketing, customers or business planning.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# SHOW CHAT HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# USER QUESTION
question = st.chat_input("Ask your business question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # BUSINESS CONTEXT
    conversation = "\n".join(
        [
            f'{m["role"]}: {m["content"]}'
            for m in st.session_state.messages[-10:]
        ]
    )

    prompt = f"""
You are Uganda Business AI, a practical assistant for small
and medium-sized businesses in Uganda.

BUSINESS INFORMATION:
Business name: {business}
Sales: UGX {sales:,.0f}
Cost of goods: UGX {cost:,.0f}
Operating expenses: UGX {expenses:,.0f}
Gross profit: UGX {gross_profit:,.0f}
Net profit: UGX {net_profit:,.0f}
Gross profit margin: {gross_margin:.1f}%
Net profit margin: {net_margin:.1f}%

YOUR RESPONSIBILITIES:
1. Give clear and practical business advice.
2. Use Ugandan examples and UGX currency where relevant.
3. Help with marketing, sales, expenses, inventory and planning.
4. Explain financial concepts in simple language.
5. Show calculations when useful.
6. Do not invent suppliers, market prices or tax laws.
7. For tax and legal questions, explain uncertainty and recommend
   checking current official Ugandan sources such as URA.
8. Clearly distinguish facts, estimates and suggestions.

CONVERSATION:
{conversation}

Answer the user's latest question.
"""

    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
        client = genai.Client(api_key=api_key)

        with st.chat_message("assistant"):
            with st.spinner("Uganda Business AI is thinking..."):
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

                answer = response.text or "I could not generate an answer. Please try again."

            st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except KeyError:
        st.error("Your Google API key has not been added to Streamlit Secrets yet.")

    except Exception as error:
        st.error("The AI connection failed. Please check your API key and app settings.")
        st.caption(str(error))
