"""
Assignment Tags: [DA3] [PY4] [VIZ1] [VIZ2] [VIZ3]
"""

import streamlit as st
import matplotlib.pyplot as plt

from data_utils import load_data

# ---------------------------------------------------------
# Load the cleaned dataset. Call the first def function without using the default value.
# ---------------------------------------------------------

df_starbucks = load_data(
    filename="usa_starbucks.csv",
    standard_brand="Starbucks")
st.title("📊 State and City Analysis")
st.markdown(
    """
    Explore how Starbucks stores are distributed across states and cities.
    Select a state to view its store count, city coverage, ownership types,
    and leading cities.
    """)
st.divider()

# ---------------------------------------------------------
# Count stores by state/province
# ---------------------------------------------------------
st.subheader("1. Top Starbucks Markets")

state_counts = df_starbucks["State/Province"].value_counts()

largest_state = state_counts.idxmax() # idxmax() index-max, State with the most stores
largest_state_count = state_counts.max()  # Number of stores in that state
#This code was based on my original work and modified with assistance from ChatGPT.
# See Section 2 of the accompanying document.

# ---------------------------------------------------------
# Count stores by city
# ---------------------------------------------------------
city_counts = df_starbucks["City"].value_counts()

largest_city = city_counts.idxmax() # idxmax() index-max, City with the most stores
largest_city_count = city_counts.max() # Number of City in that state

# ---------------------------------------------------------
# Max state and city metrics
# ---------------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="State with the Most Stores",
        value=largest_state)

with col2:
    st.metric(
        label="City with the Most Stores",
        value=largest_city)

st.info(
    f"{largest_state} has the largest number of Starbucks stores "
    f"{largest_state_count:,}, while {largest_city} ranks first among cities "
    f"with {largest_city_count:,} stores."
)

st.divider()

# ---------------------------------------------------------
# Top 10 states bar chart
# ---------------------------------------------------------

st.subheader("2. Top 10 States by Number of Stores")

# Count the number of stores in each state or region.
state_summary = (
     df_starbucks["State/Province"].value_counts()
    .reset_index(name="Number of Stores")
    .sort_values(by="Number of Stores", ascending=False))

top_10_states = state_summary.head(10)

fig_state, ax_state = plt.subplots()

ax_state.bar(
    top_10_states["State/Province"], # x-axis
    top_10_states["Number of Stores"], # y-axis
    color="#00754A")

ax_state.set_xlabel("State / Region")
ax_state.set_ylabel("Number of Stores")
ax_state.set_title("Top 10 States / Regions")

st.pyplot(fig_state)

st.divider()

# ---------------------------------------------------------
# Top 10 cities bar chart
# ---------------------------------------------------------

st.subheader("3. Top 10 Cities in Different States by Number of Stores")

# Create state selection options
# [PY4] A list comprehension
#state_options = []
#for state in df_starbucks["State/Province"].unique():
        #state_options.append(state)
#state_options = sorted(state_options)

state_options = [state for state in df_starbucks["State/Province"].unique() ]
state_options = sorted(state_options)

# State selectbox
selected_state = st.selectbox(label="Select a State", options=state_options)

# Filter the dataset by the selected state
selected_state_df = df_starbucks[df_starbucks["State/Province"] == selected_state].copy()

# Count the number of stores in each city.
city_summary = (
    selected_state_df["City"].value_counts()
    .reset_index(name="Number of Stores")
    .sort_values(by="Number of Stores", ascending=False))

# Select the top 10 cities.
top_10_cities = city_summary.head(10)

# Create the horizontal bar chart.
fig_city, ax_city = plt.subplots()

ax_city.barh(
    top_10_cities["City"], # x-axis
    top_10_cities["Number of Stores"], # y-axis
    color="#00754A")

ax_city.set_xlabel("Number of Stores")
ax_city.set_ylabel("City")
ax_city.set_title(f"Top 10 Cities in {selected_state}")

# Display the largest value at the top.
ax_city.invert_yaxis()

st.pyplot(fig_city, use_container_width=True)

st.divider()

# ---------------------------------------------------------
# Ownership analysis pie charts
# ---------------------------------------------------------

st.subheader("4. Ownership Types in Different States")

ownership_state_options = [state for state in df_starbucks["State/Province"].unique() ]
ownership_state_options = sorted(ownership_state_options)

# Select a state specifically for the ownership chart.
ownership_state = st.selectbox(
    label="Select a State for Ownership Analysis",
    options=ownership_state_options)

# Filter the dataset using the selected state.
ownership_state_df = df_starbucks[df_starbucks["State/Province"] == ownership_state].copy()

# Count stores by ownership type.
ownership_summary = (
    ownership_state_df["Ownership Type"].value_counts()
    .rename_axis("Ownership Type")
    .reset_index(name="Number of Stores"))

STARBUCKS_COLORS = ["#00754A", "#8BC9A3"]

fig_ownership, ax_ownership = plt.subplots()
ax_ownership.pie(
    ownership_summary["Number of Stores"], # Size of each slice
    labels=ownership_summary["Ownership Type"], # Label of each slice
    autopct="%1.1f%%", # Display the percentage with one decimal place
    colors=STARBUCKS_COLORS)  # Set the colors

ax_ownership.set_title(f"Ownership Distribution in {ownership_state}")

st.pyplot(fig_ownership, use_container_width=False)

st.divider()