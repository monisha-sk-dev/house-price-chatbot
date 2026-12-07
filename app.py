import streamlit as st
from fileupload import upload_file
from filereader import file_reader
from searcher import filter_houses
from prompt_analyzer import analyze_prompt

st.title("🏠 AI House Search")

file_uploaded = upload_file()

if file_uploaded:
    
    st.success("Document uploaded successfully!")
    # st.write("File Name:", file_uploaded.name)

    df = file_reader(file_uploaded)
    # Get location column dynamically
    location_col = next(
        (col for col in df.columns if col.strip().lower() == "location"),
        None
    )

    if location_col is None:
        st.error("Location column not found in CSV")

    else:
        # Get unique locations from CSV
        available_locations = (
            df[location_col]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
            .tolist()
        )


    # Debug CSV columns
    st.write("CSV Columns:", df.columns.tolist())

    search = st.text_input(
        "Describe your dream house",
        placeholder="Example: Chennai la 1 BHK below 30 lakhs"
    )

    if search:

        filters = analyze_prompt(search,available_locations)

        st.write("Extracted Filters:", filters)

        result = filter_houses(df, filters)

        if not result.empty:
            st.success(f"{len(result)} houses found!")
            st.dataframe(result, use_container_width=True)

        else:
            st.warning("No matching houses found")