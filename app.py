#stremlit:- converts python scripts into web application
#In streamlit we use only "python"
# A data analyst use streamlit to build the dashboards
#ex: Sales dashboard, student performance dashboard, IPL analysis
#streamlit creates interactive dashboards, filters, graphs, search options.
#streamlit is a python framework used to build some web applications:
#Data science dashboards, Ml web apps, Data analyst report, interactive visuals
#install library "streamlit"-->pip install streamlit
# --===========-==-==-=========-========-==========-==-==-=====
import streamlit as st
st.title("My streamlit app")
st.write("Welcome to the data analysis dashboard")
st.header("Data Analysis")
st.subheader("Sales analysis")
st.text("this is a plain text")
#user-input
Name=st.text_input("Enter your name")
st.write("Welcome",Name)
#create a number input #used when we have salary, age, etc..
age=st.number_input("Enter your age")
st.write("Your age is:",age)
#create a button
if st.button("Click me"):
    st.write("Submitted sucessfully")
#create a menu
course = st.selectbox(
    "Select a course",
    ['Python','Sql','PowerBI','Ml']
)
st.write("Selected course:",course)
#create a slider
salary=st.slider(
    "Select salary range",
    min_value=10000,max_value=100000
)
st.write("Selected salary:",salary)


