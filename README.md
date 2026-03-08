# BOM Tag Filter Tool

This Streamlit app allows users to upload a BOM Excel file and automatically remove unwanted Tag Codes.

## Features

- Upload BOM Excel file
- Automatically filter Tag Codes
- Download cleaned BOM file
- Runs entirely in browser

## Tag Rules

Deletes rows where Tag Code starts with

B0, A0, B1, B2, B9, A7, A9, AA, CA

Deletes B7 series except B708.

## Run Locally

Install requirements

pip install -r requirements.txt

Run Streamlit

streamlit run app.py