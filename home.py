import streamlit as st 
def home_page():

    st.title("Small Supermarket")

    st.write ("welcome to our mini sales app!, we are happy to have you here. ")


page = [
        st.Page("About.py", title = "About"),
        st.Page("contact.py", title = "Contact"),
        st.Page("sales.py", title ="Sales")
    ]


pg = st.navigation(page)
pg.run()
