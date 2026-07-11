import streamlit as st

# ------------------ Page Configuration ------------------
st.set_page_config(
    page_title="💄 Makeup Recommendation System",
    page_icon="💄",
    layout="centered"
)

# ------------------ Background & Styling ------------------
st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#ffe6f2,#fff0f5,#f8d7da);
}

.main .block-container{
    background: rgba(255,255,255,0.90);
    padding:2rem;
    border-radius:20px;
    box-shadow:0px 0px 15px rgba(0,0,0,0.2);
}

h1{
    color:#d63384;
    text-align:center;
}

.stButton>button{
    background:#d63384;
    color:white;
    width:100%;
    height:50px;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#ad1457;
}

</style>
""", unsafe_allow_html=True)

# ------------------ Title ------------------

st.title("💄 Makeup Recommendation System")
st.write("Find the perfect makeup look based on your skin type and occasion!")

# ------------------ User Input ------------------

name = st.text_input("👤 Enter Your Name")

skin_type = st.selectbox(
    "🌸 Select Skin Type",
    ["Oily", "Dry", "Combination", "Normal"]
)

skin_tone = st.selectbox(
    "🎨 Select Skin Tone",
    ["Fair", "Medium", "Dusky", "Dark"]
)

occasion = st.selectbox(
    "✨ Select Occasion",
    ["College", "Office", "Party", "Wedding", "Festival"]
)

# ------------------ Recommendation ------------------

if st.button("💄 Get Makeup Recommendation"):

    st.success(f"Hello {name}! Here are your recommendations.")

    st.subheader("🌟 Recommended Products")

    # Foundation
    if skin_type == "Oily":
        st.write("✔ Matte Foundation")
        st.write("✔ Oil-Free Primer")
    elif skin_type == "Dry":
        st.write("✔ Hydrating Foundation")
        st.write("✔ Moisturizing Primer")
    elif skin_type == "Combination":
        st.write("✔ Semi-Matte Foundation")
        st.write("✔ Lightweight Primer")
    else:
        st.write("✔ Natural Finish Foundation")
        st.write("✔ Silicone Primer")

    st.subheader("💋 Lipstick")

    if occasion == "Party":
        st.write("💄 Bold Red")
    elif occasion == "Wedding":
        st.write("💄 Deep Maroon")
    elif occasion == "College":
        st.write("💄 Nude Pink")
    elif occasion == "Office":
        st.write("💄 Soft Brown")
    else:
        st.write("💄 Coral Pink")

    st.subheader("👁 Eye Makeup")

    if occasion in ["Party", "Wedding"]:
        st.write("✨ Smokey Eyes")
        st.write("✨ Glitter Eyeshadow")
    else:
        st.write("✨ Natural Brown Eyeshadow")

    st.subheader("😊 Blush")

    if skin_tone == "Fair":
        st.write("🌸 Baby Pink")
    elif skin_tone == "Medium":
        st.write("🌸 Peach")
    elif skin_tone == "Dusky":
        st.write("🌸 Coral")
    else:
        st.write("🌸 Berry")

    st.subheader("💡 Beauty Tips")
    st.info("""
✔ Cleanse your face before makeup.

✔ Always apply sunscreen.

✔ Blend foundation evenly.

✔ Remove makeup before sleeping.

✔ Drink plenty of water for healthy skin.
""")

    st.balloons()

    st.success("✨ Enjoy your beautiful makeup look!")