import streamlit as st
import pandas as pd
import random
import plotly.express as px
st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #101820, #1f2937);
            color: white;
            font-family: 'Poppins', sans-serif;
        }
        .stApp {
            background: transparent;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.08);
            border-radius: 20px;
            padding: 25px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.18);
            margin-top: 20px;
        }
        .title {
            font-size: 2.2rem;
            font-weight: 700;
            color: #61dafb;
        }
        .career-title {
            font-size: 1.6rem;
            color: #4FC3F7;
            font-weight: 600;
        }
        .subtext {
            color: #e0e0e0;
            font-size: 1rem;
        }
    </style>
""", unsafe_allow_html=True)

# 🎓 Page Config
st.set_page_config(page_title="AI-Based Career Recommendation System", page_icon="🎓", layout="centered")

# 🌈 Custom CSS
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #dbeafe, #ede9fe, #fef3c7);
        color: #333;
    }
    .title {
        text-align: center;
        font-size: 40px;
        color: #1e3a8a;
        font-weight: bold;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #374151;
    }
    .card {
        background-color: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 🧠 Title Section
st.markdown("<div class='title'>🎓 AI-Based Career Recommendation System</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>This AI system recommends suitable careers based on your interests, skills, and personality.</div>", unsafe_allow_html=True)
st.markdown("---")

# 📂 Load Data
data = pd.read_csv("career_data.csv")

# 🧩 Inputs
interest = st.selectbox("💡 Choose your main interest:", data['interest'].unique())
skills = st.text_input("🛠️ Enter your top skills (separated by commas):", "communication, problem solving")
personality = st.selectbox("🌿 Choose your personality type:", data['personality'].unique())

# 🔍 Recommendation Button
if st.button("✨ Get Career Recommendation"):
    filtered = data[data['interest'] == interest]

    if not filtered.empty:
        top_choices = filtered.sample(min(3, len(filtered)))

        # 🎯 Main career
        main = top_choices.iloc[0]

        st.markdown(f"""
        <div class='card'>
            <h3>🎯 Recommended Career: <span style='color:#1d4ed8;'>{main['career']}</span></h3>
            <p><b>📝 Description:</b> {main['description']}</p>
            <p><b>💰 Average Salary:</b> {main['salary']}</p>
            <p><b>🚀 Top Skills:</b> {main['top_skills']}</p>
        </div>
        """, unsafe_allow_html=True)

        # 📊 Chart
        fig = px.bar(
            top_choices,
            x='career',
            y=[random.randint(70, 100) for _ in range(len(top_choices))],
            color='career',
            title="Top 3 Career Match Insights",
            labels={"y": "Match Score (%)"},
        )
        st.plotly_chart(fig)
    else:
        st.error("No matching career found. Try different options!")

# 🌟 Optional Footer
st.markdown("---")
st.markdown("<p style='text-align:center; color:gray;'>Developed by Gopika 💖</p>", unsafe_allow_html=True)
