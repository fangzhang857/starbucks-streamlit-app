import streamlit as st
from pathlib import Path
# ---------------------------------------------------------
# Thank you Banner
# ---------------------------------------------------------

# Replace the folder path below with the location of the assets folder on your own computer.
st.write("Thank you for exploring the Starbucks Store Explorer!")

root_dir = Path(__file__).resolve().parent.parent
video_path = root_dir / "assets" / "thankyou.mp4"

st.video(str(video_path))
