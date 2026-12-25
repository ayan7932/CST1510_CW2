import streamlit as st

from app_model.country_record import CountryRecord
from app_model.db import connect_database
from app_model.records import get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

if get_all_records(conn).empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

column = st.selectbox("Search in column", get_columns(conn))
text = st.text_input("Search text (leave blank to show everything)")
results = search_records(conn, column, text)
conn.close()

if results.empty:
    st.warning("No rows match your search.")
    st.stop()

st.dataframe(results, hide_index=True)

st.subheader("Fatality rate for one country")
row_id = st.selectbox("row_id", results["row_id"])
row = results[results["row_id"] == row_id].iloc[0]

record = CountryRecord(row["country"], row["continent"], row["cases"],
                       row["deaths"], row["population"])
st.metric(f"{record.country} ({record.continent})", f"{record.fatality_rate()}%")
