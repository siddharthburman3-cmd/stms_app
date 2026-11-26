import streamlit as st
import mysql.connector
import pandas as pd

st.title("Student Management System (STMS)")

def get_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="stms"
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM stms")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return pd.DataFrame(rows)

# Create two side-by-side buttons
col1, col2 = st.columns(2)

with col1:
    btn_records = st.button("Show All Records")

with col2:
    btn_chart = st.button("Compare Student Marks")

# Button 1: Display all records from stms
if btn_records:
    df = get_data()
    st.subheader("All Student Records")
    st.dataframe(df)

# Button 2: Display bar chart comparing students and their marks
if btn_chart:
    df = get_data()
    st.subheader("Student Marks Comparison")
    chart_data = df.set_index("name")["marks"]
    st.bar_chart(chart_data)