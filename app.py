import streamlit as st
import random 
import time 

st.set_page_config(page_title="Debate Assistant")
st.title("Whats the motion?")

def get_reply(message):
    message = message.lower()

    if "hello" in message or "안녕" in message: 
        return("text", "안녕, 만나서 반가워!")
    elif "행운" in message: 
        return ("text", get_random_luck())
    elif message in ["가위","바위","보"]:
        bot = random.choice(["가위","바위","보"])
        result = get_rps_result(message,bot)
        return ("text", f"you: {message} / Bot: {bot}/Result: {result}")
    elif "cat image" in message: 
        return ("image", get_cat_image_url())
    else: 
        return("text", "IDK.")
    
def get_random_luck():
    luck = ["good","best","soso"]
    return random.choice(luck)
def get_rps_result(user,bot): 
    if user == bot: 
        return "tie"
    elif (user == "가위" and bot == "보") or (user == "바위"and bot == "가위") or (user == "보" and bot == "바위"):
        return "You Win"
    else: 
        return "You Lose"
def get_cat_image_url(): 
    return f"https://cataas.com/cat?time={time.time()}"
    

user_input = st.text_input("what can I help you?")
if "chat_log" not in st.session_state: 
    st.session_state.chat_log = []

if st.button("SEND") and user_input: 
    st.session_state.chat_log.append(("you",user_input, "text"))
    reply_type, bot_reply = get_reply(user_input)
    st.session_state.chat_log.append(("bot", bot_reply, reply_type))

for role,msg,msg_type in st.session_state.chat_log: 
    if msg_type == "text":
        st.write(f"{role}: {msg}")
    elif msg_type == "image":
        st.image(msg, width = 300)