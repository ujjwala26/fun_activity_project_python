
import streamlit as st

st.set_page_config(
    page_title="One Special Question ❤️",
    page_icon="💕",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ff9a9e, #fad0c4);
}
h1, h2, p {
    text-align: center;
    color: #c2185b;
}
div.stButton > button {
    border-radius: 25px;
    width: 100%;
    background-color: #ff4081;
    color: white;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

questions = [
    "Do you like me? 😘",
    "Do you miss me? 🥺",
    "Am I special to you? ❤️",
    "Do you enjoy talking to me? 💕",
    "Would you choose me again? 🥰",
    "Will you always stay connected with me? 💗"
]

if "question" not in st.session_state:
    st.session_state.question = 0

if "finished" not in st.session_state:
    st.session_state.finished = False

st.title("Hey You! ❤️")
st.write("I have some special questions for you! 🥰")

if not st.session_state.finished:

    current = st.session_state.question

    st.subheader(questions[current])

    col1, col2 = st.columns(2)

    with col1:
        if st.button("YES ❤️"):
            if current == len(questions) - 1:
                st.session_state.finished = True
            else:
                st.session_state.question += 1
            st.rerun()

    with col2:
        if st.button("NO 🙄"):
            st.session_state.question = current
            st.toast("Wrong answer! 😂 Only YES is allowed ❤️")

    st.progress((current + 1) / len(questions))

else:
    st.balloons()
    st.title("I KNEW IT!! 😍❤️")
    st.subheader("You just made my day! 🥹")
    st.write("Sending you unlimited hugs and kisses! 💋")
    st.write("You are special! 💕")

    if st.button("Start Again 🔄"):
        st.session_state.question = 0
        st.session_state.finished = False
        st.rerun()
