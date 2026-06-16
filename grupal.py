import requests
import pandas as pd
import streamlit as st
import sqlite3

url = "https://datosabiertos.compraspublicas.gob.ec/PLATAFORMA/api/get_analysis/?year=2015"
# combobox con los años desde el TODOS, 2015- 2026
#Crear una sola data
#For desde 2015 - 2026
# presentan la data
# Libreria 

datos = requests.get(url).json()
df = pd.DataFrame(datos)

st.title("Datos mediante API")
st.dataframe(df)

conn = sqlite3.connect("usuarios.db")
st.write("Columnas del DataFrame:")
st.write(df.columns.tolist())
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