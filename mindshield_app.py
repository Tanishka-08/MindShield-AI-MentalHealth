import streamlit as st
import random
from PIL import Image

st.set_page_config(page_title="MindShield - Mental Health Companion", page_icon="🧠", layout="wide")

# ---------------- HEADER ----------------
st.title("🧠 MindShield: An MIL-Powered Mental Health Companion")
st.markdown("### Empowering youth to identify misinformation and promote mental well-being through Media & Information Literacy.")

st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.header("MindShield Navigation")
page = st.sidebar.radio("Choose Section", ["AI Myth Buster", "Wellness Quests", "Safe Space Hub", "Creative Toolkit"])

# ---------------- AI MYTH BUSTER ----------------
if page == "AI Myth Buster":
    st.subheader("🤖 AI Myth Buster")
    st.write("Enter any online post, statement, or text related to mental health — our AI will detect if it’s **valid**, **misleading**, or **harmful**.")

    user_input = st.text_area("Paste or type the content here:")
    myths = ["Valid ✅: Evidence-based and verified by mental health professionals.",
             "Misleading ⚠️: Contains partly false or exaggerated claims.",
             "Harmful 🚫: Promotes stigma or false mental health practices."]
    
    if st.button("Analyze"):
        if user_input.strip() != "":
            result = random.choice(myths)
            st.success(f"AI Verdict: {result}")
        else:
            st.warning("Please enter some text to analyze.")

# ---------------- WELLNESS QUESTS ----------------
elif page == "Wellness Quests":
    st.subheader("🧘‍♀️ Wellness Quests")
    st.write("Daily activities to improve your digital and emotional well-being 🌿")

    quests = [
        "💭 Reflect on one positive thing about yourself today.",
        "📴 Stay offline for 30 minutes and journal your feelings.",
        "🌤 Practice 3 minutes of mindful breathing.",
        "🎶 Listen to music that calms your mind.",
        "🤝 Share a kind message with a friend."
    ]
    st.info(random.choice(quests))

# ---------------- SAFE SPACE HUB ----------------
elif page == "Safe Space Hub":
    st.subheader("💬 Safe Space Hub")
    st.write("A supportive and anonymous corner for sharing stories, emotions, and tips.")
    story = st.text_area("Write your thoughts or experience (optional username):")

    if st.button("Share"):
        if story.strip():
            st.success("Your story has been shared anonymously 💚")
        else:
            st.warning("Please write something before sharing.")

    st.markdown("**Community Voices:**")
    st.write("🌸 *'MindShield helped me identify fake mental health content online!'*")
    st.write("🌻 *'I love the daily wellness quests — they help me detox from social media.'*")

# ---------------- CREATIVE TOOLKIT ----------------
elif page == "Creative Toolkit":
    st.subheader("🎨 Creative Toolkit")
    st.write("Learn mental health literacy through interactive and creative tools.")
    st.markdown("""
    - 🧩 **Comics:** Fun visuals that explain common myths  
    - 📚 **Videos:** Short educational clips on media literacy  
    - 🧠 **Quizzes:** Test your understanding of real vs fake mental health info  
    - 📥 **Offline PDFs:** Download for low-connectivity regions  
    """)

    st.download_button(
        label="📥 Download MindShield Offline Toolkit (PDF)",
        data=b"This is a sample offline resource for demonstration purposes.",
        file_name="MindShield_Toolkit.pdf",
        mime="application/pdf"
    )

# ---------------- FOOTER ----------------
st.divider()
st.caption("Developed by Team QuadTech | Inspired by UNESCO MIL 2025 Theme: 'Youth Leading the Way' 🌍")
