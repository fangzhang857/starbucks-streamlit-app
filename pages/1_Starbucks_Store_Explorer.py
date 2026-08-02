"""
Assignment Tags: [DA2]
"""

import streamlit as st
from pathlib import Path
from PIL import Image

from data_utils import load_data, get_dataset_overview

# ---------------------------------------------------------
# Load the cleaned dataset. Call the first def function using the default value.
# ---------------------------------------------------------


df_starbucks = load_data()

st.title("☕️ Starbucks Store Explorer")

st.markdown(
    """
   Explore Starbucks store locations, ownership types, states, and 
   cities across the United States.
    """)

st.divider() # Add a horizontal divider between two sections.

# ---------------------------------------------------------
# Overview metrics
# ---------------------------------------------------------

st.subheader("1. Dataset Overview")

# Call the second function that returns more than one value

(total_stores, total_states, total_cities, total_ownership_types) = get_dataset_overview(df_starbucks)

# Display the total number of stores, states, cities, and ownership types in four metric cards
# https://docs.streamlit.io/develop/api-reference/data/st.metric
# st.metric() displays a key number or value in a metric card.
metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
# Create four columns for four metric cards.

with metric_col1:
    st.metric(label="Total Stores",value=f"{total_stores:,}")

with metric_col2:
    st.metric(label="States",value=total_states)

with metric_col3:
    st.metric(label="Cities",value=f"{total_cities:,}")

with metric_col4:
    st.metric(label="Ownership Types", value=total_ownership_types)

# ---------------------------------------------------------
# Dataset preview
# ---------------------------------------------------------
st.divider()
st.subheader("2. Cleaned Dataset Preview")

preview_columns = [
    "Brand",
    "Original Brand",
    "Store Number",
    "Store Name",
    "Ownership Type",
    "Location",
    "lat",
    "lon"]

#https://docs.streamlit.io/develop/api-reference/data/st.dataframe
st.dataframe(df_starbucks[preview_columns].head(15), hide_index=True)
# st.dataframe() displays a DataFrame as an interactive table in Streamlit.

# ---------------------------------------------------------
# Original brand summary
# ---------------------------------------------------------
st.divider()
st.subheader("3. Original Brand Information")

st.write("The original brand values are preserved in the `Original Brand` column. "
    "For consistent analysis, the `Brand` column is standardized as Starbucks.")

# [DA2] Sort data in descending order.
# Count stores by original brand, convert the result into a DataFrame,
# rename the columns, and sort the store counts in descending order.

original_brand_summary = (
    df_starbucks["Original Brand"].value_counts()
    .reset_index(name="Number of Stores")
    .sort_values(by="Number of Stores", ascending=False ))

#This DataFrame code was based on my original work and modified with assistance from ChatGPT.
# See Section 1 of the accompanying document.

st.dataframe(original_brand_summary,hide_index=True)

# ---------------------------------------------------------
# Ownership type summary
# ---------------------------------------------------------
st.divider()
st.subheader("4. Ownership Type Summary")

ownership_summary = (
    df_starbucks["Ownership Type"].value_counts()
    .reset_index(name="Number of Stores")
    .sort_values(by="Number of Stores", ascending=False ))

st.dataframe(ownership_summary, hide_index=True)

st.caption(
    "Company Owned stores are operated directly by Starbucks, "
    "while Licensed stores are operated by authorized third-party partners."
)

# ---------------------------------------------------------
# footer image
# ---------------------------------------------------------
# Replace the folder path below with the location of the assets folder on your own computer.
root_dir = Path(__file__).resolve().parent.parent
image_path = root_dir / "assets" / "footer.png"

image_file = Image.open(image_path)

# Show your image using st.image()
# Add two line breaks to create vertical spacing on the page.
st.markdown("<br><br>", unsafe_allow_html=True)
st.image(image_file, use_container_width=True)