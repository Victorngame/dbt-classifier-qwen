# Clasificador de Imágenes DBT con Qwen2.5-VL (Ollama + Python)

Este proyecto implementa un clasificador automático de imágenes de tomosíntesis digital de mama (DBT), utilizando el modelo multimodal **Qwen2.5-VL (3B)** ejecutado de manera local mediante **Ollama**.

El sistema analiza imágenes **PNG** y produce:

- La clase predicha (`normal`, `benigna`, `accionable`, `cancerosa`)
- Una explicación breve generada por el modelo
- Un archivo CSV con todas las predicciones

Este repositorio está organizado de manera que pueda replicarse fácilmente en **Windows** sin necesidad de GPU.

---
#  Estructura del Repositorio
dbt-classifier-qwen/
│
├── src/
│ └── classify_dbt_qwen25vl.py # Script principal
│
├── README.md
└── requirements.txt
