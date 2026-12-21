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
h1, h2, h3, p {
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
div.stButton > button p {
    color: white;
}
.fly {
    position: fixed;
    bottom: -60px;
    font-size: 40px;
    pointer-events: none;
    z-index: 999;
}
</style>
""", unsafe_allow_html=True)

# (question, reply after YES, flying emoji)
questions = [
    ("Do you like me? 😘", "I knew it! My charm works 😎", "😘"),
    ("Do you miss me? 🥺", "Aww, I was hiding in your phone all along 📱", "🥺"),
    ("Am I special to you? ❤️", "Special? Like extra cheese on pizza 🍕", "❤️"),
    ("Do you enjoy talking to me? 💕", "Good, because I never stop talking 🗣️", "💬"),
    ("Would you choose me again? 🥰", "Excellent choice. No refunds! 🧾", "🥰"),
    ("Will you always stay connected with me? 💗", "Connected! Better than your Wi-Fi 📶", "💗"),
]

# One NO alert per question, in the same order: (message, flying emoji)
no_replies = [
    ("NO is banned here! Your nose is growing, Pinocchio 🤥", "🤥"),
    ("NO not allowed! You checked your phone 100 times for me 📱", "📱"),
    ("Error 404: NO not found. Only YES is installed 🤖", "🤖"),
    ("NO is illegal! Who was smiling at my messages? 👀", "👀"),
    ("Sorry, NO is on holiday forever. Please press YES 🏖️", "🌴"),
    ("NO expired yesterday! Only YES is valid now 😂", "🙈"),
]

defaults = {"question": 0, "finished": False, "no_count": 0,
            "reply": "", "emoji": "", "clicks": 0}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def react(reply, emoji):
    st.session_state.reply = reply
    st.session_state.emoji = emoji
    st.session_state.clicks += 1


def fly(emoji, run):
    # A new animation name on every click makes it play again
    html = f"<style>@keyframes up{run} {{to {{transform: translateY(-110vh) rotate(360deg);}}}}</style>"
    for i in range(10):
        html += (f"<span class='fly' style='left:{i * 10 + 2}%;"
                 f"animation: up{run} {2 + i % 4 * 0.4}s ease-in forwards;'>{emoji}</span>")
    st.markdown(html, unsafe_allow_html=True)


def say_yes():
    current = st.session_state.question
    react(questions[current][1], questions[current][2])
    st.session_state.no_count = 0
    if current == len(questions) - 1:
        st.session_state.finished = True
    else:
        st.session_state.question += 1


def say_no():
    reply, emoji = no_replies[st.session_state.question]
    st.session_state.no_count += 1
    react(reply, emoji)
    st.toast(reply)


def restart():
    for key, value in defaults.items():
        if key != "clicks":
            st.session_state[key] = value


st.title("Hey You! ❤️")
st.write("I have some special questions for you! 🥰")

if st.session_state.reply:
    st.success(st.session_state.reply)
    fly(st.session_state.emoji, st.session_state.clicks)

if not st.session_state.finished:
    current = st.session_state.question
    st.subheader(questions[current][0])

    col1, col2 = st.columns(2)
    with col1:
        # YES collects more hearts each time NO is pressed
        hearts = "❤️" * min(st.session_state.no_count + 1, 5)
        st.button(f"YES {hearts}", on_click=say_yes)
    with col2:
        st.button("NO 🙄", on_click=say_no)

    st.progress((current + 1) / len(questions))

else:
    st.balloons()
    st.title("I KNEW IT!! 😍❤️")
    st.subheader("You just made my day! 🥹")
    st.write("You are special! 💕")
    st.button("Start Again 🔄", on_click=restart)