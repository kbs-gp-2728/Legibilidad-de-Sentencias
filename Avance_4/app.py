import streamlit as st

from lectura import leer_pdf_cargado
from procesamiento import contar_con_spacy, contar_silabas
from legibilidad import calcular_legibilidad, clasificar_legibilidad

st.set_page_config(
    page_title="Legibilidad de Sentencias",
    page_icon="⚖️",
    layout="centered"
)

st.title("Legibilidad de Sentencias Judiciales")

st.write(
    "Análisis de legibilidad de sentencias judiciales "
    "ecuatorianas mediante el índice Flesch-Szigriszt."
)

st.divider()

archivo = st.file_uploader(
    "Seleccione un documento PDF",
    type=["pdf"]
)

if archivo is not None:
    st.success("Documento cargado correctamente.")
    st.write("Archivo:", archivo.name)

    if st.button("Analizar documento"):
        try:
            texto = leer_pdf_cargado(archivo)

            palabras, oraciones = contar_con_spacy(texto)
            total_palabras = len(palabras)
            silabas = sum(contar_silabas(p) for p in palabras)

            indice = calcular_legibilidad(
                total_palabras, oraciones, silabas
            )
            categoria = clasificar_legibilidad(indice)

            st.divider()
            st.subheader("Resultados del análisis")

            col1, col2, col3 = st.columns(3)

            col1.metric("Palabras", total_palabras)
            col2.metric("Oraciones", oraciones)
            col3.metric("Sílabas estimadas", silabas)

            st.metric("Índice Flesch-Szigriszt",
                      indice if indice is not None else "Sin datos")
            st.write("Clasificación INFLESZ:", categoria)

        except Exception as error:
            st.error(f"Error al analizar el documento: {error}")
