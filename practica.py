import requests
import pandas as pd
import streamlit as st
import sqlite3
import json

url = "https://datosabiertos.compraspublicas.gob.ec/PLATAFORMA/api/get_analysis/?year=2015"

datos= requests.get(url).json()
df= pd.DataFrame(datos)

st.title("Datos de los usuarios mediante APIS")
st.dataframe(df)

# Convertir columnas con diccionarios a texto JSON
df["address"] = df["address"].apply(json.dumps)
df["company"] = df["company"].apply(json.dumps)

conn = sqlite3.connect("usuarios.db")

df.to_sql(
    "usuarios",
    conn,
    if_exists="replace",
    index=False
)

df_db = pd.read_sql_query(
    "SELECT * FROM usuarios",
    conn
)

st.dataframe(df_db)

conn.close()

if st.button("Exportar a CSV"):
   df.to_csv("usuarios.csv", index=False)
   st.write("Datos exportados a CSV")

st.write(df.columns)
st.write(df.head())



