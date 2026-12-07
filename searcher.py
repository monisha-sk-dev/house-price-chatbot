import pandas as pd
import streamlit as st
import re

def filter_houses(df, filters):

    result = df.copy()

    if "bhk" in filters:

        bhk_pattern = (
            r'^\s*' + str(filters["bhk"]) + r'\s*bhk\b'
        )

        result = result[
            result["house_type"].str.contains(
                bhk_pattern,
                case=False,
                na=False,
                regex=True
            )
        ]
    # Property Type filtering
    if "property_type" in filters:

        property_type = filters["property_type"]

        result = result[
            result["house_type"].str.contains(
                r'\b' + re.escape(property_type) + r'\b',
                case=False,
                na=False,
                regex=True
            )
        ]
    if "bathrooms" in filters:

        result = result[
            pd.to_numeric(result["numBathrooms"], errors="coerce")
            == filters["bathrooms"]
        ]
    
    # 2. Filter Budget
    if "max_price" in filters:

        result = result[
            pd.to_numeric(result["price"], errors="coerce")
            <= filters["max_price"]
        ]

    # 3. Filter Location
    if "location" in filters:

        result = result[
            result["location"].astype(str).str.contains(
                filters["location"],
                case=False,
                na=False
            )
        ]

    ## negotiate price filter
    if "bargain" in filters:
        result = result[result["isNegotiable"].str.lower() == "Negotiable".lower()]

    # if "advance" in filters:
    #     # result = result[
    #     #     pd.to_numeric(result["SecurityDeposit"], errors="coerce")
    #     #     <= filters["advance"]
    #     # ]
    #     result = result
    # elif "advance" not in filters:
    #     result = result[
    #        result["SecurityDeposit"].str.lower() == "No Deposit".lower()
            
    #         ]

    return result