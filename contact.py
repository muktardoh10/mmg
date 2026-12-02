import streamlit as st 

st.title(" Small Supermarket Registered Form")
st.subheader("Registered Below")

last_name = st.text_input("Enter Your Name")
first_name = st.text_input("Enter Your Fist Name")
age = st.number_input("Enter Your Age")
phone_number = st.number_input("Enter Your Phone Number")

if st.button("Submit"):
    if last_name == "" or first_name == "" or age == "" or phone_number == "":
        st.error("Please Fill In The Missing Info")
    else:
        st.success("Registration Successful")
        st.write(f"Weclome {last_name},{first_name},To Small Supermarket Your {phone_number} and {age}")