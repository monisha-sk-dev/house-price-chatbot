import spacy
import re
import streamlit as st

nlp = spacy.load("en_core_web_sm")


def analyze_prompt(user_prompt, available_locations):
   
    prompt = user_prompt.lower().strip()

    doc = nlp(prompt)
    # st.write("lemma")
    for token in doc:
        st.write(f"{token} -> {token.lemma_}")
    for ent in doc.ents:
        st.write(ent.text, ent.start_char, ent.end_char, ent.label_)

    filters = {}

    # 1. Extract BHK
    bhk_match = re.search(
        r'\b(\d+)\s*(?:bhk|bedrooms?|beds?)\b',
        prompt
    )


    if bhk_match:
        bhk = int(bhk_match.group(1));
        filters["bhk"] = bhk

    # 2. Extract Property Type
    property_types = [
        "independent house",
        "apartment",
        "villa",
        "house",
        "flat",
        "plot"
    ]
    for property_type in sorted(property_types, key=len, reverse=True):
        if re.search(
        r'\b' + re.escape(property_type) + r'\b',
        prompt
        ):
            filters["property_type"] = property_type
            break

    
  

    # 3. Combine BHK + Property Type
    # if bhk is not None and property_type:

    #     filters["house_type"] = (
    #         f"{bhk} BHK {property_type}"
    #     ).title()

    # elif property_type:

    #     filters["house_type"] = property_type.title()

    # elif bhk is not None:

    #     filters["house_type"] = f"{bhk} BHK"

    # 4. Extract Budget
    price_match = re.search(
        r'\b(\d+(?:\.\d+)?)\s*'
        r'(crores?|cr|lakhs?|lakh|k|thousands?)\b',
        prompt
    )

    if price_match:

        amount = float(price_match.group(1))
        unit = price_match.group(2).lower()

        if unit in ["crore", "crores", "cr"]:
            filters["max_price"] = int(amount * 10000000)

        elif unit in ["lakh", "lakhs"]:
            filters["max_price"] = int(amount * 100000)

        elif unit in ["k", "thousand", "thousands"]:
            filters["max_price"] = int(amount * 1000)

    # 5. Extract Location - Dataset Matching
    normalized_locations = [
        str(location).strip()
        for location in available_locations
        if str(location).strip()
    ]

    for location in sorted(normalized_locations, key=len, reverse=True):

        pattern = r'(?<!\w)' + re.escape(location.lower()) + r'(?!\w)'

        if re.search(pattern, prompt):
            filters["location"] = location
            break

    # 6. Extract Location - spaCy NER Fallback
    if "location" not in filters:

        for ent in doc.ents:

            if ent.label_ in ["GPE", "LOC"]:
                filters["location"] = ent.text.title()
                break

    # 7. Extract Area (sqft)
    area_match = re.search(
        r'\b(\d+(?:,\d+)?)\s*(?:sq\.?\s*ft|sqft|square feet)\b',
        prompt
    )

    if area_match:
        filters["area"] = int(
            area_match.group(1).replace(",", "")
        )

    # 8. Extract Bathrooms
    bathroom_match = re.search(
        r'\b(\d+)\s*(?:bathrooms?|baths?)\b',
        prompt
    )

    if bathroom_match:
        filters["bathrooms"] = int(bathroom_match.group(1))

    # 9. Extract Intent
    if re.search(r'\b(buy|purchase|buying)\b', prompt):

        filters["intent"] = "buy"

    elif re.search(r'\b(rent|rental|lease)\b', prompt):

        filters["intent"] = "rent"

    #Advance Amount
    if re.search(r'\b(advance|deposit)\b', prompt):
        filters["advance"] = True
        advance_amount_match = re.search(r'\b(\d+(?:\.\d+)?)\s*(crores?|cr|lakhs?|lakh|k|thousands?)\b', prompt)
        if advance_amount_match:
            amount = float(advance_amount_match.group(1))
            unit = advance_amount_match.group(2).lower()
            if unit in ["crore", "crores", "cr"]:
                filters["advance_amount"] = int(amount * 10000000)
            elif unit in ["lakh", "lakhs"]:
                filters["advance_amount"] = int(amount * 100000)

    else:
        filters["advance"] = False
    
    
    ###barging
    if re.search(r'\b(bargain|negotiate |negotiable)\b', prompt):
        filters["bargain"] = True

    else:
        filters["bargain"] = False

    ### furniture
    if re.search(r'\b(furnished|unfurnished|semi-furnished)\b', prompt):
        furniture_match = re.search(r'\b(furnished|unfurnished|semi-furnished)\b', prompt)
        if furniture_match:
            filters["furniture"] = furniture_match.group(1).lower()

    return filters
