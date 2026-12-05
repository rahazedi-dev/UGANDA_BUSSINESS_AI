
import streamlit as st
from google import genai

# --------------------------------
# PAGE SETTINGS
# --------------------------------

st.set_page_config(
    page_title="Uganda Business Intelligence",
    page_icon="🇺🇬",
    layout="wide"
)

st.title("🇺🇬 Uganda Business Intelligence")
st.subheader("Your General AI and Uganda Business Assistant")

st.write(
    "Ask questions about business, finance, education, "
    "technology, science and everyday life."
)

# --------------------------------
# BUSINESS FINANCIAL CALCULATOR
# --------------------------------

st.header("📊 Business Financial Calculator")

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

gross_profit = sales - cost
net_profit = gross_profit - expenses

gross_margin = (
    gross_profit / sales * 100 if sales > 0 else 0
)

net_margin = (
    net_profit / sales * 100 if sales > 0 else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("Gross profit", f"UGX {gross_profit:,.0f}")
col2.metric("Net profit", f"UGX {net_profit:,.0f}")
col3.metric("Net margin", f"{net_margin:.1f}%")

st.write(f"Gross profit margin: {gross_margin:.1f}%")

if net_profit < 0:
    st.error("Your business is making a loss.")
elif net_profit == 0:
    st.warning("Your business is breaking even.")
else:
    st.success("Your business is making a profit.")

st.divider()

# --------------------------------
# AI ASSISTANT
# --------------------------------

st.header("🤖 Ask Uganda Business Intelligence")

st.write(
    "Ask me about any topic. I can also help you "
    "analyse and grow your business in Uganda."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# DISPLAY PREVIOUS MESSAGES

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# RECEIVE QUESTION

question = st.chat_input("Ask your question here...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # KEEP RECENT CONVERSATION CONTEXT

    conversation = "\n".join(
        [
            f'{m["role"]}: {m["content"]}'
            for m in st.session_state.messages[-10:]
        ]
    )

    # AI INSTRUCTIONS

    prompt = f"""
You are UGANDA BUSINESS INTELLIGENCE.

You are a general-purpose AI assistant with specialist
knowledge of Uganda and its business environment.

You can answer questions across many subjects, including:

- Business and entrepreneurship
- Finance, accounting and economics
- Marketing and management
- Uganda taxation and regulations
- Medicine and health education
- Science and technology
- Education and research
- Programming and engineering
- Agriculture and manufacturing
- History, politics and international affairs
- Everyday questions and personal development

YOUR RESPONSE STYLE:

1. Answer the user's actual question directly.
2. Do not restrict yourself to business questions.
3. Discuss controversial and sensitive topics objectively.
4. Do not unnecessarily refuse harmless educational questions.
5. Explain difficult subjects clearly.
6. Give examples and practical steps where useful.
7. Distinguish facts, estimates and opinions.
8. Never invent facts, prices, statistics or sources.
9. Explain uncertainty when information is incomplete.
10. For current Ugandan laws and taxes, recommend checking
    official sources such as the Uganda Revenue Authority.
11. Respect applicable safety requirements.

BUSINESS INTELLIGENCE:

When users ask business questions, act as a business analyst.
Help with market research, investment analysis, pricing,
profit calculations, inventory, cash flow, competitors,
business planning and business growth.

Use Ugandan context and UGX currency where relevant.

CURRENT BUSINESS INFORMATION:

Business name: {business}
Sales: UGX {sales:,.0f}
Cost of goods: UGX {cost:,.0f}
Operating expenses: UGX {expenses:,.0f}
Gross profit: UGX {gross_profit:,.0f}
Net profit: UGX {net_profit:,.0f}

CONVERSATION HISTORY:

{conversation}

Answer the latest user question.
"""

    # CONNECT TO GEMINI

    try:
        api_key = st.secrets["GOOGLE_API_KEY"]

        client = genai.Client(api_key=api_key)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

                answer = response.text

                if not answer:
                    answer = "I could not generate an answer. Please try again."

            st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except KeyError:
        st.error(
            "Google API key is missing. "
            "Please add GOOGLE_API_KEY in Streamlit Secrets."
        )

    except Exception as error:
        st.error("The AI connection failed.")
        st.caption(str(error))
