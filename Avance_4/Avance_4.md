# Avance 4 — Mejora del procesamiento lingüístico y creacion de la interfaz web

## Objetivo

Mejorar la identificación de oraciones en textos judiciales y tambien implementar una interfaz web básica mediante Streamlit que nos permita el análisis de legibilidad de documentos PDF.

## Actividades realizadas

- Corrección del conteo de oraciones que contienen abreviaturas jurídicas como "Art.".
- Incorporación de la función corregir_oraciones en el procesamiento lingüístico.
- Implementación de pruebas automáticas para verificar la corrección de oraciones.
- Desarrollo de una interfaz web mediante Streamlit.
- Integración de la lectura de documentos PDF con el cálculo de legibilidad.
- Visualización de los indicadores y la clasificación INFLESZ.

## Funcionamiento

El archivo procesamiento.py incorpora una función que permite unir fragmentos de oraciones separados incorrectamente por determinadas abreviaturas.

El archivo lectura.py incorpora la función leer_pdf_cargado, que permite extraer el texto de los documentos PDF cargados desde la interfaz web.

El archivo app.py integra la lectura del documento, el procesamiento lingüístico mediante spaCy y el cálculo del índice Flesch-Szigriszt.

Para instalar las librerías y los recursos necesarios desde la carpeta Avance_4:

```powershell
py -m pip install -r requirements.txt
py -m spacy download es_core_news_sm
py -m nltk.downloader punkt_tab
```

Para ejecutar la interfaz web se debe utilizar el comando:

```powershell
py -m streamlit run app.py
```

La aplicación nos permite seleccionar un documento PDF y con un boton que dice "Analizar documento" que servira para visualizar los resultados.

## Resultados

Para esto se realizó una prueba utilizando el documento de sentencia.pdf

| Indicador | Antes de la corrección | Después de la corrección |
|---|---:|---:|
| Palabras | 126 | 126 |
| Oraciones | 8 | 7 |
| Sílabas estimadas | 273 | 273 |
| Índice Flesch-Szigriszt | 56,10 | 53,85 |
| Clasificación INFLESZ | Normal | Algo difícil |

Los resultados obtenidos desde la interfaz web coincidieron con los resultados del procesamiento que fueron ejecutados en la terminal ya que permiten comprobar la corrección del conteo de oraciones en el documento de prueba y el funcionamiento de la interfaz web. Los archivos que se ejecutaron fueron: test_lectura.py, test_legibilidad.py y test_procesamiento.py con 4 pruebas automáticas correctas cada uno.


