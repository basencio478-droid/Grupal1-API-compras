import requests
import pandas as pd
import streamlit as st
import sqlite3

# Combobox con los años
opciones = ["TODOS"] + list(range(2015, 2027))
anio = st.selectbox("Seleccione un año", opciones)

# Crear una sola data
if anio == "TODOS":
    lista_df = []

    # For desde 2015 hasta 2026
    for year in range(2015, 2027):
        url = f"https://datosabiertos.compraspublicas.gob.ec/PLATAFORMA/api/get_analysis/?year={year}"

        try:
            datos = requests.get(url, timeout=10).json()
            df_temp = pd.DataFrame(datos)
            df_temp["anio"] = year
            lista_df.append(df_temp)
        except:
            st.warning(f"No se pudo obtener información del año {year}")

    df = pd.concat(lista_df, ignore_index=True)

else:
    url = f"https://datosabiertos.compraspublicas.gob.ec/PLATAFORMA/api/get_analysis/?year={anio}"
    datos = requests.get(url).json()
    df = pd.DataFrame(datos)

st.title("Datos mediante API")
st.dataframe(df)

# Base de datos SQLite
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

st.subheader("Datos almacenados en SQLite")
st.dataframe(df_db)

conn.close()

# Exportar CSV
if st.button("Exportar a CSV"):
    df.to_csv("usuarios.csv", index=False)
    st.success("Datos exportados a CSV")

