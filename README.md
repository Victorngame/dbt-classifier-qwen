# Clasificación de Tomosíntesis Digital de Mama (DBT) con Qwen2-VL

Este repositorio contiene el código utilizado para un proyecto de tesis cuyo objetivo
es **clasificar mamografías en tomosíntesis digital de mama (DBT)** en cuatro categorías:

- `normal`
- `benigna`
- `accionable` (sospechosa)
- `cancerosa`

El enfoque principal es **zero-shot** usando el modelo generativo
[Qwen2-VL](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct) como clasificador
multimodal (imagen + texto), y la obtención de métricas clásicas de evaluación
(accuracy, sensibilidad, especificidad, F1, matriz de confusión).

---

## Descripción general

1. Se parte del dataset **Breast-Cancer-Screening-DBT** disponible en TCIA.
2. Las imágenes originales en formato **DICOM** se convierten a **PNG** (un archivo por vista).
3. El modelo Qwen2-VL-2B-Instruct recibe cada imagen y un prompt clínico en español.
4. El modelo genera:
   - una **categoría** (normal, benigna, accionable, cancerosa)
   - una **explicación clínica breve**
5. Las predicciones se guardan en un CSV.
6. El CSV se cruza con el archivo de etiquetas **BCS-DBT-labels-train-v2.csv**
   para calcular:
   - matriz de confusión,
   - accuracy,
   - sensibilidad,
   - especificidad,
   - F1-score por clase.

---

## Estructura del repositorio
.
├── notebooks/
│   └── ClasificadorDBT.ipynb        # Notebook principal (ejecución en Google Colab)
│   └── requirements.txt                 # Lista de dependencias
└── README.md                        # Este archivo
