#install pandas, streamlit, plotly, numpy
#import libraries
import streamlit as st
import pandas as pd
import plotly.express as px

#Webpage configration
st.set_page_config(
    page_title="PhonePe Pulse Dashboard",
    layout="wide"
)
#Title
st.title("PhonePe Pulse Analytics Dashboard")
#Load the data
transaction_df = pd.read_csv("Agg_Transaction.csv")
users_df = pd.read_csv("Agg_Users.csv")
insurance_df = pd.read_csv("Agg_Insurence.csv")
#sidebar filters for state and year
st.sidebar.header("Filters")
selected_state = st.sidebar.multiselect(
    "select state",
    transaction_df['State'].unique(),
    default=transaction_df['State'].unique()
)
#create filter on year
selected_year = st.sidebar.multiselect(
    "Select year",
    transaction_df['Year'].unique(),
    default=transaction_df['Year'].unique()
)
#filter transaction data
filtered_transaction = transaction_df[
    (transaction_df['State'].isin(selected_state)) &
    (transaction_df['Year'].isin(selected_year))
]
#KPI :- key performence indicator  cards
total_transaction = filtered_transaction['Transaction_count'].count()
total_amount = filtered_transaction['Transaction_amount'].sum()

col1,col2 = st.columns(2)
col1.metric("Total transactions", f"{total_transaction:,}")
col2.metric("Total amount", f"{total_amount:,}")

st.divider()

#transaction analysis
st.subheader("Transaction amount state wise")
state_transaction = filtered_transaction.groupby('State')['Transaction_amount'].sum().reset_index()
#st.write(state_transaction)
# Draw aplot to visualise statewise transactions
fig1 = px.bar(
    state_transaction,
    x="State",
    y="Transaction_amount",
    text_auto=True,
    title = "state wise transaction amount"
)
st.plotly_chart(fig1, use_container_width=True)
#draw a plot for transaction type distribution
st.subheader("Transaction Type Analysis")
transaction_type = filtered_transaction.groupby('Transaction_type')['Transaction_amount'].sum().reset_index()
#pie plot
fig2 = px.pie(
    transaction_type,
    names='Transaction_type',
    values='Transaction_amount',
    title ="Transaction Type Analysis"
)
st.plotly_chart(fig2, use_container_width=True)