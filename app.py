import streamlit as st
import pandas as pd
from backend.preprocess import parse_transactions
from backend.insights import make_budget_summary, get_spending_insights
from services.ibm_granite import ask_granite
from app.components.charts import plot_budget_pie
from app.components.inputs import profile_form


st.set_page_config(page_title="Personal Finance Chatbot")
st.title("Personal Finance Chatbot (Granite + Streamlit)")


# Profile input
profile = profile_form()


# CSV upload
uploaded = st.file_uploader("Upload transactions CSV (columns: date,description,amount)", type=["csv"])
if uploaded:
df = pd.read_csv(uploaded)
df = parse_transactions(df)
st.write("### Sample transactions", df.head())


summary = make_budget_summary(df, profile)
st.write("### Budget Summary")
st.dataframe(summary)
plot_budget_pie(summary)


insights = get_spending_insights(df)
st.write("### Spending Insights")
for i, s in enumerate(insights, 1):
st.write(f"{i}. {s}")


# Ask a question
query = st.text_input("Ask the chatbot a finance question")
if st.button("Ask Granite") and query:
# assemble small context
context = {
"profile": profile,
"summary": summary.to_dict() if 'summary' in locals() else None
}
resp = ask_granite(query, context)
st.write("### Granite response")
st.write(resp)