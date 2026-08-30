
# ============================================================
#              SOLAR ENERGY PREDICTION
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib

from sklearn.base import BaseEstimator, TransformerMixin


# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="Solar Energy Prediction",
    page_icon="☀️",
    layout="centered"
)


# ============================================================
# DATAFRAME IMPUTER
# ============================================================

class DataFrameImputer(
    BaseEstimator,
    TransformerMixin
):

    def __init__(
        self,
        categorical_cols,
        numeric_cols
    ):

        self.categorical_cols = categorical_cols
        self.numeric_cols = numeric_cols


    def fit(self, X, y=None):

        X = X.copy()

        self.cat_fill_values_ = {}

        for col in self.categorical_cols:

            mode = X[col].mode(
                dropna=True
            )

            if len(mode) > 0:

                self.cat_fill_values_[col] = (
                    mode.iloc[0]
                )

            else:

                self.cat_fill_values_[col] = (
                    "Unknown"
                )

        self.num_fill_values_ = {}

        for col in self.numeric_cols:

            self.num_fill_values_[col] = (
                X[col].median()
            )

        return self


    def transform(self, X):

        X = X.copy()

        for col in self.categorical_cols:

            X[col] = X[col].fillna(
                self.cat_fill_values_[col]
            )

        for col in self.numeric_cols:

            X[col] = X[col].fillna(
                self.num_fill_values_[col]
            )

        return X


# ============================================================
# FREQUENCY ENCODER
# ============================================================

class FrequencyEncoder(
    BaseEstimator,
    TransformerMixin
):

    def __init__(self, columns):

        self.columns = columns


    def fit(self, X, y=None):

        X = X.copy()

        self.frequency_maps_ = {}

        for col in self.columns:

            freq = X[col].value_counts(
                normalize=True
            )

            self.frequency_maps_[col] = (
                freq.to_dict()
            )

        return self


    def transform(self, X):

        X = X.copy()

        for col in self.columns:

            X[col] = (
                X[col]
                .map(
                    self.frequency_maps_[col]
                )
                .fillna(0)
            )

        return X


# ============================================================
# HEADING
# ============================================================

st.title("☀️ Solar Energy Prediction")

st.write(
    "Enter the solar project details below "
    "to estimate annual PV energy production."
)


# ============================================================
# LOAD MODEL
# ============================================================

MODEL_PATH = "solar_best_model(2).pkl"


try:

    model = joblib.load(
        MODEL_PATH
    )

    st.success(
        "Solar Energy Prediction Model Loaded Successfully!"
    )

except Exception as e:

    st.error(
        "Unable to load the model."
    )

    st.exception(e)

    st.stop()


# ============================================================
# INPUT SECTION
# ============================================================

st.header("Project Information")


# ============================================================
# INTERCONNECTION DATE
# ============================================================

interconnection_date = st.date_input(
    "Interconnection Date"
)


# ============================================================
# CATEGORICAL INPUTS
# ============================================================

city = st.text_input(
    "City/Town"
)

zip_code = st.text_input(
    "Zip"
)

substation = st.text_input(
    "Substation"
)

circuit_id = st.text_input(
    "Circuit ID"
)

developer = st.text_input(
    "Developer"
)

utility = st.text_input(
    "Utility"
)

county = st.text_input(
    "County"
)

division = st.text_input(
    "Division"
)

metering_method = st.text_input(
    "Metering Method"
)


# ============================================================
# NUMERICAL INPUTS
# ============================================================

pv_size_dc = st.number_input(
    "Estimated PV System Size (kWdc)",
    min_value=0.0,
    value=500.0,
    step=1.0
)

pv_size_ac = st.number_input(
    "PV System Size (kWac)",
    min_value=0.0,
    value=400.0,
    step=1.0
)

number_projects = st.number_input(
    "Number of Projects",
    min_value=0,
    value=10,
    step=1
)


# ============================================================
# REQUIRED COLUMNS
# ============================================================

required_columns = [

    "City/Town",
    "Zip",
    "Substation",
    "Circuit ID",
    "Developer",
    "Utility",
    "County",
    "Division",
    "Metering Method",
    "Weekday",

    "Estimated PV System Size (kWdc)",
    "PV System Size (kWac)",
    "Number of Projects",

    "Year",
    "Month",
    "Quarter",
    "Day",
    "WeekOfYear",
    "DayOfYear"
]


# ============================================================
# PREDICTION BUTTON
# ============================================================

if st.button(
    "🔮 Predict Solar Energy",
    use_container_width=True
):

    # --------------------------------------------------------
    # DATE FEATURES
    # --------------------------------------------------------

    date = pd.to_datetime(
        interconnection_date
    )

    year = date.year

    month = date.month

    quarter = date.quarter

    day = date.day

    weekday = date.day_name()

    week_of_year = int(
        date.isocalendar().week
    )

    day_of_year = date.dayofyear


    # --------------------------------------------------------
    # CREATE INPUT DATAFRAME
    # --------------------------------------------------------

    input_data = {

        "City/Town": city,

        "Zip": zip_code,

        "Substation": substation,

        "Circuit ID": circuit_id,

        "Developer": developer,

        "Utility": utility,

        "County": county,

        "Division": division,

        "Metering Method": metering_method,

        "Weekday": weekday,

        "Estimated PV System Size (kWdc)": (
            pv_size_dc
        ),

        "PV System Size (kWac)": (
            pv_size_ac
        ),

        "Number of Projects": (
            number_projects
        ),

        "Year": year,

        "Month": month,

        "Quarter": quarter,

        "Day": day,

        "WeekOfYear": week_of_year,

        "DayOfYear": day_of_year
    }


    input_df = pd.DataFrame(
        [input_data]
    )


    # --------------------------------------------------------
    # CHECK REQUIRED COLUMNS
    # --------------------------------------------------------

    missing_columns = [

        col
        for col in required_columns

        if col not in input_df.columns
    ]


    if missing_columns:

        st.error(
            "Required columns are missing:"
        )

        st.write(
            missing_columns
        )

        st.stop()


    # --------------------------------------------------------
    # ORDER COLUMNS
    # --------------------------------------------------------

    input_df = input_df[
        required_columns
    ]


    # --------------------------------------------------------
    # SHOW INPUT
    # --------------------------------------------------------

    st.subheader(
        "Input Sent to Model"
    )

    st.dataframe(
        input_df
    )


    # --------------------------------------------------------
    # NULL CHECK
    # --------------------------------------------------------

    null_count = (
        input_df.isnull()
        .sum()
        .sum()
    )


    if null_count > 0:

        st.warning(
            f"{null_count} missing value(s) found. "
            "The saved pipeline will handle them."
        )

    else:

        st.success(
            "No missing values in user input."
        )


    # --------------------------------------------------------
    # PREDICTION
    # --------------------------------------------------------

    try:

        prediction = model.predict(
            input_df
        )

        predicted_energy = (
            prediction[0]
        )


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        st.subheader(
            "☀️ Prediction Result"
        )

        st.metric(
            label="Estimated Annual PV Energy Production",
            value=f"{predicted_energy:,.2f} kWh"
        )


    except Exception as e:

        st.error(
            "Prediction failed."
        )

        st.exception(e)