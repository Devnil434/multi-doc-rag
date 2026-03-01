import streamlit as st

def login():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.authenticated:
        st.title("Login Required!!!")
        username = st.text_input("Usename")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == "admin" and password == "1234":
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Invalid credentials!!!!")

            return False
        return True