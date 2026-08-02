"""
Name:  Fang Zhang
CS602: 2026 Summer Semester
Data:  08032026
Which data set you used: usa_starbucks
URL:
Link to your web application on Streamlit Cloud (if posted)
Description:
This interactive application explores Starbucks store locations across the United States.

This file is
Assignment Tags: [ST4]
"""

import streamlit as st
from pathlib import Path
from PIL import Image  #Import the Image module from the Pillow image-processing library.

st.sidebar.markdown(
    """
    ### ☕️ About

    Explore Starbucks store locations, ownership types,
    states, and cities across the United States.
    """
) # ### creates a level-three heading in Markdown.

# ---------------------------------------------------------
# Cover. [ST4] Image
# ---------------------------------------------------------

# Get the folder where Starbucks_Cover.py is located
BASE_DIR = Path(__file__).resolve().parent

# Create the full path to the banner image
image_path = BASE_DIR / "assets" / "banner.png"

image_file = Image.open(image_path)

# Show the image using st.image()
st.image(image_file, use_container_width=True)