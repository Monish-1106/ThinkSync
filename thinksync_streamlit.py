# thinksync_streamlit.py
import streamlit as st
from thinksync_core import generate_batch, generate_one

st.set_page_config(page_title="ThinkSync — Idea Generator", layout="centered")
st.title("ThinkSync — Creative Idea Generator")
st.write("Generate creative product / project / story ideas instantly.")

col1, col2 = st.columns([1, 2])
with col1:
    n = st.number_input("How many ideas", min_value=1, max_value=20, value=6, step=1)
    seed_input = st.number_input("Seed (0=rand)", min_value=0, value=0, step=1)
    gen_btn = st.button("Generate")

with col2:
    audience = st.text_input("Audience (optional)", placeholder="e.g. remote teams")
    topic = st.text_input("Topic / Keyword (optional)", placeholder="e.g. music collaboration")

if gen_btn:
    use_seed = None if seed_input == 0 else seed_input
    steer = {}
    if audience:
        steer["audience"] = audience
    if topic:
        steer["concept"] = topic
    ideas = generate_batch(n, seed=use_seed, steer=steer)
    st.subheader("Ideas")
    for i, idea in enumerate(ideas, 1):
        st.markdown(f"**{i}.** {idea}")
else:
    st.info("Choose options and click **Generate**.")
