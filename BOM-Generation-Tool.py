import streamlit as st
import pandas as pd
from datetime import datetime

st.title("BOM Tag Filter Tool")
st.write("Upload a BOM Excel file to remove unwanted Tag Codes.")

# Tag rules
DELETE_PREFIX = [
    "B0", "A0", "B1", "B2", "B9",
    "A7", "A9", "AA", "CA"
]

DELETE_B7_EXCEPT = "B708"
TAG_COLUMN = "Tag Code"


uploaded_file = st.file_uploader("Upload BOM Excel file", type=["xlsx","xls"])

if uploaded_file:

    df = pd.read_excel(uploaded_file, engine="openpyxl")

    st.subheader("Preview of uploaded data")
    st.dataframe(df.head())

    if TAG_COLUMN not in df.columns:
        st.error(f"Column '{TAG_COLUMN}' not found in file.")
    else:

        tags = df[TAG_COLUMN].astype(str)

        prefix_condition = tags.str.startswith(tuple(DELETE_PREFIX), na=False)

        b7_condition = tags.str.startswith("B7", na=False) & ~tags.str.startswith(DELETE_B7_EXCEPT, na=False)

        delete_mask = prefix_condition | b7_condition

        filtered_df = df[~delete_mask].copy()

        deleted_rows = delete_mask.sum()

        st.write(f"Rows removed: {deleted_rows}")
        st.write(f"Rows remaining: {len(filtered_df)}")

        timestamp = datetime.now().strftime("%d%m%y_%H%M")

        output_file = f"Filtered_BOM_{timestamp}.xlsx"

        filtered_df.to_excel(output_file, index=False)

        with open(output_file, "rb") as file:
            st.download_button(
                label="Download Filtered BOM",
                data=file,
                file_name=output_file,
                mime="application/vnd.ms-excel"
            )