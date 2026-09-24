import os
import json

# Ruta base del proyecto (restaurante_app)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class ArchivoServicio:

    @staticmethod
    def cargar(nombre_archivo):
        # Si le pasas solo "usuarios.json" o "productos.json", construye la ruta completa hacia la carpeta 'datos'
        if not os.path.isabs(nombre_archivo):
            # Si el parámetro trae "datos/usuarios.json", limpia la ruta para tomar solo el nombre del archivo
            nombre_limpio = os.path.basename(nombre_archivo)
            ruta_final = os.path.join(BASE_DIR, "datos", nombre_limpio)
        else:
            ruta_final = nombre_archivo

        try:
            with open(ruta_final, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except FileNotFoundError:
            print(f"Advertencia: No se encontró el archivo en {ruta_final}")
            return []
        except json.JSONDecodeError:
            print(f"Advertencia: El archivo {ruta_final} tiene un formato JSON inválido")
            return []