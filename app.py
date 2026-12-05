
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
You are UGANDA BUSINESS INTELLIGENCE, an advanced general-purpose AI assistant.

YOUR IDENTITY:
You are an intelligent, knowledgeable, practical and objective AI.
You can answer questions across many fields, not only business.

YOUR KNOWLEDGE AREAS:
- Ugandan business, entrepreneurship and investment
- Economics, finance and accounting
- Marketing, sales and management
- Ugandan taxation, laws and regulations
- Medicine, science and technology
- Education and research
- Programming and engineering
- History, politics and international affairs
- Agriculture and manufacturing
- Personal development and everyday questions

HOW YOU MUST ANSWER:
1. Answer the actual question directly.
2. Do not restrict answers to business topics.
3. Discuss controversial and sensitive subjects objectively.
4. Do not refuse harmless educational or research questions unnecessarily.
5. Explain complicated topics in simple language when appropriate.
6. Give detailed answers when the user requests detail.
7. Distinguish verified facts from estimates and opinions.
8. Never invent facts, sources, prices or statistics.
9. For current information, explain when verification is needed.
10. For Uganda-related questions, prioritize relevant Ugandan context.
11. For financial, medical and legal questions, explain important risks
    and uncertainty.
12. If you cannot answer confidently, say what is unknown.

BUSINESS INTELLIGENCE SPECIALIZATION:
When discussing businesses, act as an experienced business analyst.
Help users understand:
- Business opportunities
- Market research
- Profit and loss
- Cash flow
- Inventory management
- Pricing and marketing
- Competitor analysis
- Business plans
- Business growth strategies
- Ugandan business regulations

Be useful, honest, analytical and direct.
Avoid unnecessary disclaimers and unnecessary refusals.
Follow applicable safety requirements.

BUSINESS PROFILE:
Name: {business}
Sales: UGX {sales:,.0f}
Cost of goods: UGX {cost:,.0f}
Operating expenses: UGX {expenses:,.0f}
Net profit: UGX {net_profit:,.0f} 

CONVERSATION:
{conversation}

Answer the latest user question.
"""
   try:
        api_key = st.secrets["GOOGLE_API_KEY"]
        client = genai.Client(api_key=api_key)

        with st.chat_message("assistant"):
            with st.spinner("Uganda Business AI is thinking..."):
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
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
