import streamlit as st
import pandas as pd
import pickle
from pathlib import Path


st.set_page_config(
    page_title="🎮 Video Game Sales Predictor",
    page_icon="🎯",
    layout="centered"
)


st.markdown("""
<style>
    .main-title {
        background: linear-gradient(90deg, #3f2b96, #a8c0ff);
        padding: 22px;
        border-radius: 12px;
        text-align: center;
        color: white;
        font-size: 28px;
        font-weight: 700;
        margin-bottom: 25px;
    }
    .box {
        background-color: #f7f7f7;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #ddd;
        margin-bottom: 20px;
    }
    .predict-btn button {
        width: 100%;
        height: 50px;
        font-size: 20px;
        border-radius: 10px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


st.markdown('<div class="main-title">🎮 Video Game Global Sales Predictor</div>',
            unsafe_allow_html=True)

st.write("Provide basic release features and get an instant sales prediction.")


model_path = Path("sales_model.pkl")

if not model_path.exists():
    st.error("❌ 'sales_model.pkl' not found. Please add the model file to this folder.")
else:
    model = pickle.load(open(model_path, "rb"))

st.markdown("### 📌 Enter Game Details")

with st.container():
    st.markdown('<div class="box">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    
    genre = col1.selectbox("Genre", 
                           ["Action", "Adventure", "RPG", "Shooter", "Sports", "Racing", "Platform"])

    platform = col2.selectbox("Platform", 
                              ["PS4", "PS3", "Xbox One", "Xbox 360", "PC", "Switch"])

    
    year = st.number_input("Year of Release", min_value=1980, max_value=2035, value=2015)

    col3, col4 = st.columns(2)

    critic_score = col3.number_input("Critic Score (0–100)", 0, 100, 80)
    user_score = col4.number_input("User Score (0–10)", 0.0, 10.0, 8.0)

    st.markdown('</div>', unsafe_allow_html=True)

if st.button("🔮 Predict Global Sales"):
    if not model_path.exists():
        st.stop()

    input_df = pd.DataFrame(
        [[genre, platform, year, critic_score, user_score]],
        columns=["Genre", "Platform", "Year_of_Release", "Critic_Score", "User_Score"]
    )

    prediction = model.predict(input_df)[0]
    st.success(f"### 🎯 Predicted Global Sales: **{prediction:.2f} million units**")
    st.balloons()
st.markdown("---")
st.markdown("<center>Made with ❤️ using Streamlit</center>", unsafe_allow_html=True)
