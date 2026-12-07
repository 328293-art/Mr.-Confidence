from pathlib import Path
import random
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Confidence Coach", page_icon="🎤", layout="centered")

DATA_FILE = Path(__file__).parent / "confidence_practice.csv"

st.title("🎤 Confidence Coach")
st.write("Build confidence one small conversation or speaking practice at a time.")

if not DATA_FILE.exists():
    st.error("I can't find confidence_practice.csv. Put it in the same folder as app.py.")
    st.stop()

data = pd.read_csv(DATA_FILE)

required_columns = {
    "category", "situation", "practice_prompt",
    "starter_example", "confidence_tip", "respect_note"
}
missing = required_columns - set(data.columns)
if missing:
    st.error(f"The CSV is missing these columns: {', '.join(sorted(missing))}")
    st.stop()

if data.empty or data[list(required_columns)].isna().any().any():
    st.error("The practice dataset is empty or has missing information.")
    st.stop()

categories = ["All topics"] + sorted(data["category"].unique().tolist())
chosen_category = st.selectbox("What would you like to practice?", categories)

if chosen_category == "All topics":
    choices = data
else:
    choices = data[data["category"] == chosen_category]

if "completed" not in st.session_state:
    st.session_state.completed = []

if "current_id" not in st.session_state:
    st.session_state.current_id = None

st.subheader("Your practice challenge")

if st.button("Give me a practice challenge"):
    st.session_state.current_id = random.choice(choices.index.tolist())

# If the category changes, select a suitable challenge when needed.
if st.session_state.current_id not in choices.index.tolist():
    st.session_state.current_id = choices.index[0]

challenge = data.loc[st.session_state.current_id]

st.markdown(f"### {challenge['situation']}")
st.write(challenge["practice_prompt"])

with st.expander("See an example starter"):
    st.write(challenge["starter_example"])

with st.expander("Confidence tip"):
    st.write(challenge["confidence_tip"])

with st.expander("Respect and boundaries"):
    st.write(challenge["respect_note"])

challenge_id = int(st.session_state.current_id)
if challenge_id not in st.session_state.completed:
    if st.button("Mark this practice as completed"):
        st.session_state.completed.append(challenge_id)
        st.success("Nice work! Every small step counts.")
else:
    st.success("You completed this practice challenge.")

st.divider()
st.subheader("My practice progress")
completed_count = len(st.session_state.completed)
total_count = len(data)
st.write(f"Completed: **{completed_count} of {total_count}** challenges")
st.progress(completed_count / total_count)

st.caption(
    "Reminder: confidence grows with practice. You can take things at your own pace, "
    "and you never have to pressure yourself or anyone else."
)
