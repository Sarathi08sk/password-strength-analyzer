import streamlit as st
import re
import math

st.title("🔐 Password Strength Analyzer")

password = st.text_input("Enter your password", type="password")

def check_password(password):
    return {
        "length": len(password) >= 8,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "digit": bool(re.search(r"\d", password)),
        "special": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))
    }

def calculate_entropy(password):
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"\d", password): charset += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): charset += 32

    if charset == 0:
        return 0

    return len(password) * math.log2(charset)

if password:
    rules = check_password(password)
    score = sum(rules.values())
    entropy = calculate_entropy(password)

    st.subheader(f"Score: {score}/5")
    st.progress(score / 5)

    st.write(f"Entropy: {round(entropy, 2)}")

    if score < 3:
        st.error("Weak Password ❌")
    elif score < 5:
        st.warning("Moderate Password ⚠️")
    else:
        st.success("Strong Password 💪")

    st.subheader("Suggestions:")
    for key, value in rules.items():
        if not value:
            st.write(f"- Improve {key}")

def crack_time(entropy):
    guesses_per_sec = 1e9  # 1 billion guesses/sec

    seconds = 2 ** entropy / guesses_per_sec

    if seconds < 60:
        return "Instantly 😬"
    elif seconds < 3600:
        return f"{int(seconds/60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds/3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds/86400)} days"
    else:
        return f"{int(seconds/31536000)} years 🔥"
    
st.write(f"Estimated time to crack: {crack_time(entropy)}") 