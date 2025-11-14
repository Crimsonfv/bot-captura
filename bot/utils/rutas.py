import tkinter as tk
from tkinter import filedialog
import json

def seleccionar_archivo():
    # Crear ventana raíz (se mantiene oculta)
    root = tk.Tk()
    root.withdraw()  # Ocultar la ventana principal
    
    # Abrir diálogo para seleccionar archivo
    ruta_archivo = filedialog.askopenfilename(
        title="Selecciona un archivo",
        filetypes=[
            ("Todos los archivos", "*.*"),
            ("Archivos de texto", "*.txt"),
            ("Archivos Python", "*.py")
        ]
    )
    
    # Verificar si se seleccionó un archivo
    if ruta_archivo:
        print(f"Archivo seleccionado: {ruta_archivo}")
        
        # Guardar la ruta en un JSON
        datos = {
            "ruta_archivo": ruta_archivo,
            "nombre_archivo": ruta_archivo.split("/")[-1]  # Extraer nombre del archivo
        }
        
        with open("ruta_guardada.json", "w", encoding="utf-8") as archivo_json:
            json.dump(datos, archivo_json, indent=4, ensure_ascii=False)
        
        print("Ruta guardada en ruta_guardada.json")
        return ruta_archivo
    else:
        print("No se seleccionó ningún archivo")
        return None

# Ejecutar la función
if __name__ == "__main__":
    seleccionar_archivo()