import streamlit as st
import requests

st.set_page_config(page_title="SpeakElevate AI", layout="centered")
st.markdown("""
<style>

/* Background gradient */
.stApp {
    background: linear-gradient(135deg, #141E30, #243B55);
}

/* Main container styling */
.block-container {
    background-color: white;
    padding: 3rem;
    border-radius: 20px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.2);
    color: black !important;
}

/* Fix all text inside white card */
h1, h2, h3, h4, h5, h6, p, label {
    color: black !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #6C63FF, #8E2DE2);
    color: white;
    border-radius: 10px;
    height: 3em;
    font-weight: bold;
}

.stButton > button:hover {
    opacity: 0.85;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* Make input background light */
input {
    background-color: #f5f5f5 !important;
    color: black !important;
}

/* Make password field light too */
div[data-baseweb="input"] {
    background-color: #f5f5f5 !important;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* Gradient background */
.stApp {
    background: linear-gradient(135deg, #141E30, #243B55);
}

/* Main content area */
.block-container {
    background-color: white;
    padding: 3rem;
    border-radius: 20px;
    box-shadow: 0px 15px 40px rgba(0,0,0,0.3);
    margin-top: 2rem;
}

/* Improve text visibility */
h1, h2, h3, p {
    color: #111111;
}

</style>
""", unsafe_allow_html=True)

BACKEND_URL = "http://127.0.0.1:8000"

if "token" not in st.session_state:
    st.session_state.token = None

# ---------------- AUTH FUNCTIONS ---------------- #

def login():
    response = requests.post(
        f"{BACKEND_URL}/login",
        data={
            "username": st.session_state.login_email,
            "password": st.session_state.login_password
        }
    )

    if response.status_code == 200:
        data = response.json()
        st.session_state.token = data["access_token"]
    else:
        st.error("Invalid credentials")

def signup():
    response = requests.post(
        f"{BACKEND_URL}/signup",
        json={
            "name": st.session_state.signup_name,
            "email": st.session_state.signup_email,
            "password": st.session_state.signup_password
        }
    )

    if response.status_code == 200:
        st.success("Account created! Please login.")
    else:
        st.error("Signup failed. Email may already exist.")


def logout():
    st.session_state.clear()
    st.rerun()

# ---------------- UI ---------------- #

if not st.session_state.token:

    col1, col2 = st.columns([1, 1])

    with col1:
        st.image("frontend/logo.png", width="stretch")
        st.image("frontend/second_img.png", width="stretch")
        st.image("frontend/third_img.png", width="stretch")

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.title("🎤SpeakElevate AI")
        st.markdown("### AI-Powered Communication & Growth Platform")

        tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])

    # -------- LOGIN TAB -------- #
    with tab1:
        st.text_input("Email", key="login_email")
        st.text_input("Password", type="password", key="login_password")
        st.button("Login", width="stretch", on_click=login)

    # -------- SIGNUP TAB -------- #
    with tab2:
        st.text_input("Full Name", key="signup_name")
        st.text_input("Email", key="signup_email")
        st.text_input("Password", type="password", key="signup_password")
        st.button("Create Account", width="stretch", on_click=signup)

else:
    with st.container():
        st.success("Login successful!")
        st.markdown("## 🎉 You are logged in!")
        st.markdown("Use the sidebar to navigate to Dashboard or Practice Mode.")

        if st.button("Logout"):
            logout()