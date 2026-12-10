# Avance 5 – Carga y análisis de múltiples documentos PDF

## Actividades realizadas

- Implementación de la carga simultánea de múltiples archivos PDF mediante Streamlit.
- Procesamiento individual de cada documento.
- Cálculo del índice Flesch-Szigriszt y clasificación mediante la escala INFLESZ.
- Presentación de resultados en una tabla comparativa.
- Implementación del control de errores durante el análisis.
- Ejecución de pruebas de funcionamiento.

## Funcionamiento

Ahora la plataforma ya no solamente permite subir un solo pdf sino varios documentos PDF y analizarlos mediante el botón "Analizar documentos".

El sistema recorre cada archivo, extrae su contenido mediante las herraminetas PyMuPDF y utiliza spaCy para identificar las palabras y oraciones. Posteriormente, realiza el conteo aproximado de sílabas, calcula el índice de legibilidad y determina su clasificación INFLESZ.

Los resultados se almacenan y se presentan en una tabla comparativa.

## Ejecución del programa

Instalar las dependencias:

```bash
py -m pip install -r requirements.txt
py -m spacy download es_core_news_sm
py -m nltk.downloader punkt_tab
```

Para ejecutar la aplicación se utiliza los siguientes comandos:

```bash
py -m streamlit run app.py
```

## Resultados

Se realizó una prueba con dos documentos de sentencias judiciales, obteniendo los siguientes resultados:

| Indicador | Sentencia de mayo | Sentencia de octubre |
|---|---:|---:|
| Palabras | 15628 | 4662 |
| Oraciones | 678 | 227 |
| Sílabas estimadas | 35237 | 10207 |
| Índice Flesch-Szigriszt | 43,31 | 49,90 |
| Clasificación INFLESZ | Algo difícil | Algo difícil |

La sentencia de octubre presenta un índice de legibilidad superior al de la sentencia de mayo, aunque ambas pertenecen a la categoría "Algo difícil".

También se ejecutaron 12 pruebas unitarias de lectura, procesamiento lingüístico y cálculo de legibilidad, obteniendo resultados satisfactorios.

Seleccionar los documentos PDF y presionar el botón "Analizar documentos".