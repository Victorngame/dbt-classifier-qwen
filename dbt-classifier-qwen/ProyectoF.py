import os
import csv
import subprocess


# CONFIGURACIÓN

# Carpeta donde están tus PNG de DBT
IMAGES_DIR = r"C:\Users\victo\OneDrive\Desktop\imagenespng"

# CSV de salida
OUTPUT_CSV = "predicciones_qwen25vl.csv"

# Nombre del modelo en Ollama
MODEL = "qwen2.5vl:3b"

# Prompt
PROMPT = """
Eres un radiólogo experto en tomosíntesis digital de mama (DBT).
Clasifica la imagen en UNA SOLA de estas categorías:

- normal
- benigna
- accionable (sospechosa)
- cancerosa

Primero escribe solo la categoría (normal, benigna, accionable o cancerosa).
Después, en otra oración, explica brevemente tu razonamiento clínico.
"""

def run_ollama(image_path: str) -> str:
    try:
        cmd = [
            "ollama", "run", MODEL,
            PROMPT.strip(),
            image_path,
        ]
        print("[DEBUG] Ejecutando:", " ".join(cmd))

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print("[ERROR OLLAMA]", result.stderr.strip())
            return f"[ERROR OLLAMA] {result.stderr.strip()}"

        out = result.stdout.strip()
        print("[DEBUG] Salida modelo:", out[:200], "...")
        return out

    except Exception as e:
        print("[ERROR PYTHON]", e)
        return f"[ERROR PYTHON] {e}"


def parse_class_from_output(text: str) -> str:
    t = text.lower()

    if "[error" in t:
        return "error"

    if "cancerosa" in t:
        return "cancerosa"
    if "accionable" in t or "sospechosa" in t:
        return "accionable"
    if "benigna" in t:
        return "benigna"
    if "normal" in t:
        return "normal"

    return "desconocida"


# PROCESO PRINCIPAL

def main():
    if not os.path.isdir(IMAGES_DIR):
        print(f"[ERROR] La carpeta de imágenes no existe:\n{IMAGES_DIR}")
        return

    images = [
        f for f in os.listdir(IMAGES_DIR)
        if f.lower().endswith(".png")
    ]

    if not images:
        print(f"[ADVERTENCIA] No se encontraron PNG en:\n{IMAGES_DIR}")
        return

    print(f"Se encontraron {len(images)} imágenes.")
    print("Modelo:", MODEL)
    print("CSV de salida:", OUTPUT_CSV)

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["imagen", "clase_predicha", "prediccion_completa"])

        for i, img_name in enumerate(images, start=1):
            img_path = os.path.join(IMAGES_DIR, img_name)
            print(f"\n[{i}/{len(images)}] Clasificando: {img_name}")

            output_text = run_ollama(img_path)
            predicted_class = parse_class_from_output(output_text)

            writer.writerow([img_name, predicted_class, output_text])

    print("\nProceso terminado.")
    print("CSV guardado en:", os.path.abspath(OUTPUT_CSV))


if __name__ == "__main__":
    main()
