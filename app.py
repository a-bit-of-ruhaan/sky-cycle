import streamlit as st
from backend import get_weather

st.set_page_config(
    page_title="SKYCYCLE",
    layout="wide",
)

with open("style.css", "r", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown('<div class="weather-shell">', unsafe_allow_html=True)


st.markdown('<h1 class="brand">SKYCYCLE</h1>', unsafe_allow_html=True)


st.markdown('<h3>Select Your City</h3>', unsafe_allow_html=True)
city = st.text_input("City", value="London", label_visibility="hidden")

weather = get_weather(city)

if weather is None:
    st.warning("Weather data could not be loaded for that location.")
    st.stop()

header_col, meta_col = st.columns([2, 1])

with header_col:
    st.markdown(
        f"""
        <div class="header-panel">
            <div class="header-label">Live weather</div>
            <div class="header-temp">{weather['temp_c']}°C</div>
            <div class="header-sub">{weather['desc']} • Feels like {weather['feels_like_c']}°C</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with meta_col:
    st.markdown(
        f"""
        <div class="meta-card">
            <div class="meta-title">Location</div>
            <p class="meta-text">{weather['region']}</p>
            <div class="meta-note">{weather['country']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

metric_cols = st.columns(2)
metric_items = [
    ("Humidity", f"{weather['humidity']} %"),
    ("Wind Speed", f"{weather['wind_speed']} km/h"),
    ("Wind Direction", weather['wind_direction']),
    ("Region", weather['region']),
]

for idx, (label, value) in enumerate(metric_items):
    with metric_cols[idx % 2]:
        st.metric(label=label, value=value)

st.markdown('</div>', unsafe_allow_html=True)