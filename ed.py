import streamlit as st
import pandas as pd
import plotly.express as px
#title
st.title("Sales Dashboard")
st.markdown("Analyze regional sales data interactively!")

#Load data
df = pd.read_csv("sales_data.csv",parse_dates=['Date'])
#Sidebar Filters
st.sidebar.header("Filter data")
region=st.sidebar.multiselect("Select Region",options=df['Region'].unique(),default=df['Region'].unique())
category = st.sidebar.multiselect("Select Category",options = df['Category'].unique(),default=df['Category'].unique())


#filter data
filtered_df = df[(df['Region'].isin(region)) & (df['Category'].isin(category))]
st.write("Available columns:", df.columns.tolist())

#Metrics
total_sales = filtered_df['Amount'].sum()
total_orders = filtered_df.shape[0]
total_units = filtered_df['Quantity'].sum()

st.metric("Total Sales",f"${total_sales:,.2f}")
st.metric("Total Orders", total_orders)
st.metric("Total Unit Sold",total_units)

#Sales by Region
region_chart = filtered_df.groupby('Region')['Amount'].sum().reset_index() 
fig_region = px.bar(region_chart,x='Region',y='Amount',title = 'Sales by Region',color = 'Region')
st.plotly_chart(fig_region)

#Time series
time_chart = filtered_df.groupby('Date')['Amount'].sum().reset_index()
fig_time = px.line(time_chart,x='Date',y='Amount',title = 'Sales Over Time')
st.plotly_chart(fig_time)

