"""
Assignment Tags: [DA1][DA2][DA7][DA9][PY1][PY2][PY3]
"""

# --------------------------------------------------
# Load and clean the dataset
# --------------------------------------------------
import pandas as pd
import streamlit as st
from pathlib import Path

# ---------------------------------------------------------
# Streamlit page configuration
# ---------------------------------------------------------


@st.cache_data
# Cache the function result so Streamlit does not reload and clean the same dataset every time the app reruns.

# [PY1] Define a function with two parameters.
# Both parameters have default values
def load_data(filename="usa_starbucks.csv", standard_brand="Starbucks"):

    # Define the folder path where the CSV file is stored
    # Replace the folder path below with the location of the assets folder on your own computer.
    base_dir = Path(__file__).resolve().parent
    file_path = base_dir / filename

    df = pd.read_csv(file_path)

    # -----------------------------------------------------
    # [DA9] Add a new column on DataFrame columns. Preserve and standardize the Brand column
    # -----------------------------------------------------

    # "Original Brand" is not included in the original CSV.
    # It is created here to preserve the original brand names before the Brand column is standardized.
    df["Original Brand"] = df["Brand"]

    # The original dataset includes Starbucks and a small number of related brands,
    # such as Teavana and Evolution Fresh.
    # For this Starbucks-focused project, all records are standardized as Starbucks.
    df["Brand"] = standard_brand

    # -----------------------------------------------------
    # [DA1] Clean or manipulate data. Handle missing values
    # -----------------------------------------------------

    # Replace missing phone numbers with a readable label.
    # Replace missing values with "Unknown".
    df["Phone Number"] = df["Phone Number"].replace("", "Unknown")

    # Replace missing postcodes with "Unknown".
    df["Postcode"] = (df["Postcode"].replace("", "Unknown"))

    # -----------------------------------------------------
    # Prepare latitude and longitude for mapping
    # -----------------------------------------------------

    # Rename latitude and longitude using lowercase names for mapping.
    df = df.rename(columns={"Latitude": "lat","Longitude": "lon"})

    # -----------------------------------------------------
    # [DA9] Add new columns
    # -----------------------------------------------------

    # Combine city and state into one location label.
    df["Location"] = (df["City"]+ ", "+ df["State/Province"])

    # -----------------------------------------------------
    # [DA7] drop a column
    # -----------------------------------------------------
    df.drop(columns=["Timezone"], inplace=True)

    # Reset the row index after cleaning.
    df = df.reset_index(drop=True)

    return df

# -----------------------------------------------------
# [PY2] A function that returns more than one value
# -----------------------------------------------------

def get_dataset_overview(df):
    """
    Calculate and return key summary values for the dataset.
    """

    total_stores = len(df)
    total_states = df["State/Province"].nunique()
    total_cities = df["City"].nunique()
    total_ownership_types = df["Ownership Type"].nunique()

    return total_stores, total_states, total_cities, total_ownership_types

# -----------------------------------------------------
# [PY3] A function that returns one value
# This function will be called in at least two pages.
# [DA2] Sort data in ascending order.
# -----------------------------------------------------

def get_sorted_options(df, column_name):
    """
    Return a sorted list of unique, non-missing values from a selected DataFrame column.
    """

    sorted_options = sorted(df[column_name].dropna().unique().tolist())

    return sorted_options