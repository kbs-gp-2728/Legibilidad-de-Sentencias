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

archivos = st.file_uploader(
    "Seleccione los documentos PDF",
    type=["pdf"],
    accept_multiple_files=True
)

if archivos:
    st.success(f"Documentos cargados: {len(archivos)}")

    if st.button("Analizar documentos"):
        resultados = []

        for archivo in archivos:
            try:
                texto = leer_pdf_cargado(archivo)

                palabras, oraciones = contar_con_spacy(texto)
                total_palabras = len(palabras)
                silabas = sum(contar_silabas(p) for p in palabras)

                indice = calcular_legibilidad(
                    total_palabras, oraciones, silabas
                )

                categoria = clasificar_legibilidad(indice)

                resultados.append({
                    "Documento": archivo.name,
                    "Palabras": total_palabras,
                    "Oraciones": oraciones,
                    "Sílabas estimadas": silabas,
                    "Índice Flesch-Szigriszt": indice,
                    "Clasificación INFLESZ": categoria
                })

            except Exception as error:
                st.error(f"Error en {archivo.name}: {error}")

        if resultados:
            st.subheader("Resultados del análisis")
            st.dataframe(resultados, use_container_width=True)