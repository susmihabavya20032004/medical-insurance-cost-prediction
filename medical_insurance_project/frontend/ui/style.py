import streamlit as st
import base64


# ---------- BACKGROUND IMAGE ----------

def set_background(image_file):

    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


# ---------- GLASS CARD START ----------

def glass_container():

    st.markdown(
        """
        <style>

        .glass-card {
            background: rgba(255,255,255,0.9);
            padding: 30px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }

        </style>

        <div class="glass-card">
        """,
        unsafe_allow_html=True
    )


# ---------- GLASS CARD END ----------

def close_container():

    st.markdown("</div>", unsafe_allow_html=True)