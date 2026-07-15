import streamlit as st
from Password_utils import calculate_entropy, estimate_cracking_time

CHARSET_SIZE = 94

st.set_page_config(page_title="Password Strength Analyzer")

st.title("🔐 Password Strength Analyzer")

st.write("Enter your password below.")

password = st.text_input("Password", type="password")

if st.button("Analyze Password"):

    if password == "":
        st.warning("Please enter a password.")

    else:
        entropy = calculate_entropy(password, CHARSET_SIZE)

        cracking_time = estimate_cracking_time(password, CHARSET_SIZE)

        st.success("Analysis Completed")

        st.write(f"**Password Length :** {len(password)}")

        st.write(f"**Entropy :** {entropy:.2f} bits")

        st.write(f"**Estimated Cracking Time :** {cracking_time}")

        # Password Strength
        if entropy < 40:
            st.error("Strength : Weak")

        elif entropy < 60:
            st.warning("Strength : Medium")

        elif entropy < 80:
            st.info("Strength : Strong")

        else:
            st.success("Strength : Very Strong")