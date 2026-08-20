import pandas as pd
import requests
import streamlit as st

st.set_page_config(
    page_title="FD Prop Finder", page_icon="🎯", layout="centered"
)

st.markdown(
    """
    <style>
    .stApp { background-color: #0e1117; color: white; }
    .prop-card {
        background-color: #161b22;
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 10px;
        border: 1px solid #30363d;
    }
    </style>
""",
    unsafe_allow_html=True,
)

st.title("🎯 FanDuel Prop Finder")
st.write("Live Mobile Odds & Prop Scanner")

# Demo mock data (Replace with API key when ready)
df = pd.DataFrame(
    {
        "player": ["LeBron James", "Stephen Curry", "Anthony Davis"],
        "stat": ["Points", "Threes", "Rebounds"],
        "line": [25.5, 4.5, 11.5],
        "selection": ["Over", "Under", "Over"],
        "price": [-115, -105, -120],
    }
)

selected_player = st.selectbox(
    "Filter by Player", ["All"] + list(df["player"].unique())
)
if selected_player != "All":
    df = df[df["player"] == selected_player]

for index, row in df.iterrows():
    st.markdown(
        f"""
        <div class="prop-card">
            <h3>{row['player']}</h3>
            <p><b>Market:</b> {row['stat']}</p>
            <p><b>FD Line:</b> {row['selection']} {row['line']} 
               <span style="color: #58a6ff;">({row['price']})</span></p>
        </div>
        """,
        unsafe_allow_html=True,
    )
