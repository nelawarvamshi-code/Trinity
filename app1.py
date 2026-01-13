import streamlit as st
st.title("Creating a calculator app")

num1=st.number_input("Enter first number:")
num2=st.number_input("Enter second number:")
operation=st.selectbox("Choose operation:",["Add","Subtract","Multiply","Divide"])

if st.button("calculate"):
    if operation=="Add":
        result=num1+num2
    elif operation=="Subtract":
        result=num1-num2
    elif operation=="Multiply":
        result=num1*num2
    elif operation=="Divide":
        if num2!=0:
            result=num1/num2
        else:
            result="Error! Division by zero."
    st.write("The result is:",result)

    