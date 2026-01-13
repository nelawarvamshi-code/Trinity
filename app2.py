import streamlit as st
st.title("Some basic commands like slider button etc")

age=st.slider("Enter your age:",1,100)
city=st.selectbox("Choose your city:",["delhi","mumbai","pune","banglore"])


if st.button("show details"):
    st.write("Your age is:",age)
    st.write("Your city is:",city)