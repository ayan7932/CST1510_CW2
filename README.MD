AI Assistant Dashboard

About the Project

This project is an AI-powered Streamlit application that helps users view and manage data through an interactive dashboard.

It includes data viewing, dashboard visualisation, data management and an Ask AI feature. It is designed for users who want to explore and interact with their data easily.

Data

The project retrieves data using an API through fetch_data.py and stores the data in the database using load_data.py.

Data files include:https://disease.sh/v3/covid-19/countries

* raw.csv
* users.txt
* app.db

Run the Project

Install the required packages:

python -m pip install -r requirements.txt

Fetch the data:

python fetch_data.py

Load the data into the database:

python load_data.py

Start the Streamlit application:

streamlit run main.py

Ask AI Configuration

To use the Ask AI feature, copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and add the required API key.

Never upload your API key or secrets file.

Project Structure

File / Folder	Purpose
fetch_data.py	Fetches data from the API
load_data.py	Loads data into the database
main.py	Runs the Streamlit application
pages/	Contains application pages
app_model/	Contains database and application logic
requirements.txt	Lists required Python packages
tests/	Contains project tests

Features

* Data viewing
* Interactive dashboard
* Data management
* AI-powered assistance
* Database integration