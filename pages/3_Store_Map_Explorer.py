"""
Assignment Tags:
[PY4][ST1][ST2][ST3][DA4][MAP]
"""

import streamlit as st
import pydeck as pdk # Create interactive maps
from data_utils import load_data, get_sorted_options

df_starbucks = load_data()
st.title("🗺️ Store Map Explorer")
st.markdown(
    """
    Explore Starbucks store locations by state, city, and ownership type. Use the filters below to update
    the store table and interactive map.
    """)

st.divider()

# ---------------------------------------------------------
# Part 1: Create filter options
# ---------------------------------------------------------

# [PY3]Call a function that returns one value: get_sorted_options.
# The returned value is a sorted list of states and regions.
state_options = get_sorted_options(df_starbucks,"State/Province")

# Add "All States" to the beginning of the list.
state_options = ["All States"] + state_options

st.subheader("Store Filters")
# https://docs.streamlit.io/develop/api-reference/data/st.metric
filter_col1, filter_col2, filter_col3 = st.columns(3)

# [ST1] Selectbox

with filter_col1:
    selected_state = st.selectbox(label="Select a State", options=state_options)
    #https://docs.streamlit.io/develop/api-reference/widgets/st.selectbox

# [DA4] Filter by one condition

if selected_state == "All States":
    state_filtered_df = df_starbucks.copy()
    # Copy the filtered data to avoid modifying the original DataFrame
else:
    state_filtered_df = df_starbucks[df_starbucks["State/Province"] == selected_state].copy()
    # Copy the filtered data to avoid modifying the original DataFrame

# [ST2] Multiselect, [PY4] List comprehension

# Create a list of cities from the currently selected state.
#city_options = []
#for value in state_filtered_df["City"].unique():
     #city_options.append(value)
#city_options=sorted(city_options)

# The list comprehension below is a shorter version of the for loop above.

city_options = [city for city in state_filtered_df["City"].unique()]
city_options=sorted(city_options)

with filter_col2:
    selected_cities = st.multiselect(
        label="Select One or More Cities",
        options=city_options,
        placeholder="Leave blank to include all cities")
    #https://docs.streamlit.io/develop/api-reference/widgets/st.multiselect

# [ST3] Radio button. Ownership type options.
# [PY3]Call a function that returns one value: get_sorted_options.

ownership_options = get_sorted_options(state_filtered_df,"Ownership Type")
ownership_options = ["All Ownership Types"] + ownership_options

with filter_col3:
    #https://docs.streamlit.io/develop/api-reference/widgets/st.radio
    selected_ownership = st.radio(label="Select Ownership Type",options=ownership_options)

st.divider()

# ---------------------------------------------------------
# Part 2: Apply all selected filters
# ---------------------------------------------------------

filtered_df = state_filtered_df.copy()

# Apply the city filter only when at least one city is selected.
if selected_cities:
    filtered_df = filtered_df[filtered_df["City"].isin(selected_cities)].copy()

#This code was based on my original work and modified with assistance from ChatGPT.
# See Section 3 of the accompanying document.

# Apply the ownership filter when a specific ownership type is selected.
if selected_ownership != "All Ownership Types":
    filtered_df = filtered_df[filtered_df["Ownership Type"] == selected_ownership].copy()

# Filtered result summary
st.subheader("Filtered Store Results")

result_col1, result_col2, result_col3 = st.columns(3)

with result_col1:
    st.metric(label="Cities Included",value=filtered_df["City"].nunique())

with result_col2:
    st.metric(label="Matching Stores", value=f"{len(filtered_df):,}")

with result_col3:
    st.metric(label="Ownership Types",value=filtered_df["Ownership Type"].nunique())

st.divider()

# -----------------------------------------------------
# Part 3: [MAP] Detailed interactive map based on the professor's PyDeck example.
# -----------------------------------------------------

view_state = pdk.ViewState( # Create the initial map view
    latitude=filtered_df["lat"].mean(), # Center latitude
    longitude=filtered_df["lon"].mean(),# Center longitude
    zoom=4, # Initial map zoom level. zoom=1,4,7,10,13,16
    pitch=0) # Map tilt angle

store_layer = pdk.Layer( #Creat a layer on the map.
    type="ScatterplotLayer", # Display each store as a circular marker.
    data=filtered_df, # Data is filtered_df.
    get_position="[lon, lat]", # Set marker positions using longitude and latitude.
    get_radius=7000, # Set the radius of each marker in meters.
    get_color=[0, 117, 74], # Use the Starbucks green color
    pickable=True) # Enable hover interaction and tooltips

# Create a tooltip to display store details when the user hovers over a store marker.
tool_tip = {
    "html": """
        <b>Store Name:</b> {Store Name}<br/> 
        <b>Address:</b> {Street Address}<br/>
        <b>City:</b> {City}<br/>
        <b>State / Province:</b> {State/Province}<br/>
        <b>Ownership Type:</b> {Ownership Type}<br/>
        <b>Store Number:</b> {Store Number}<br/>
        <b>Phone Number:</b> {Phone Number}
    """,
    "style": {
        "backgroundColor": "#00754A",
         "color": "white"
    }
} # </b> bold, <br/> new line

# Combine the map style, initial view, store layer, tooltip, and Mapbox token into one interactive map.
store_map = pdk.Deck(
    map_provider="mapbox",
    map_style="mapbox://styles/mapbox/dark-v11",  # Use the Mapbox dark-style basemap
    initial_view_state=view_state,  # Set the initial map center and zoom
    layers=[store_layer], # Add the Starbucks store marker layer
    tooltip=tool_tip,  # Show store details when hovering
    api_keys={"mapbox":st.secrets["MAPBOX_TOKEN"]})
              # Provide the Mapbox access token

st.pydeck_chart(store_map) # Show the map in app
