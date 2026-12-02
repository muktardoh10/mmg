import streamlit as st 

st.title("Small Supermarket Cal")
st.subheader("Input Your Product Below")

balance = 30000
correct_pin = 1234

st.write("Rice -- 2000")
st.write("Beans -- 3000")
st.write("Yam -- 5000")
st.write("Garri -- 6000")

item = st.selectbox("choose item", ["Rice", "Beans", "Yam", "Garri"])
entered_pin = st.text_input("Enter Your Pin", type = "password")

if st.button("calculate"):

    # if entered_pin != correct_pin:
    #     st.error("Invalid Pin")

    # else:
    if item == "Rice" and balance < 2000:
        st.error("insufficient balance")
    elif item == "Beans" and balance < 3000 :
        st.error("insufficint balance")
    elif item == "Yam" and balance < 5000:
        st.error("insufficient balance")

    elif item == "Garri" and balance < 6000:
        st.error("insufficient balance")

    else:
        if item == "Rice":
            new_balance = balance - 2000
            st.write(f"new balance:{new_balance}")
            st.success("You Successfully Buy Rice")

        elif item == "Beans":
            new_balance = balance - 3000
            st.write(f"new balance:{new_balance}")
            st.success("You Successfully Buy Beans")

        elif item == "Yam":
            new_balance = balance - 5000
            st.write(f"new balance:{new_balance}")
            st.success("You Successfully Buy Yam")

        else:
            new_balance = balance - 6000
            st.write(f"new balance:{new_balance}")
            st.success("You Succesfully Buy Garri")



    