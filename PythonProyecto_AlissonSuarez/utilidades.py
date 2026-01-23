import json
import os

def cargar_gastos():
    # Lee los gastos del archivo JSON y retorna una lista
    try:
        if os.path.exists("gastos.json"):
            with open("gastos.json", "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
                if contenido:
                    return json.loads(contenido)
                else:
                    return []
        else:
            return []
    except json.JSONDecodeError:
        print("Advertencia: el archivo estaba corrupto, se creara uno nuevo")
        return []
    except Exception as e:
        print(f"Error al cargar los gastos: {e}")
        return []


def guardar_gastos(lista_gastos):
    # Guarda la lista de gastos en el archivo JSON
    try:
        with open("gastos.json", "w", encoding="utf-8") as archivo:
            json.dump(lista_gastos, archivo, indent=4)
        return True
    except Exception as e:
        print(f"Error al guardar los gastos: {e}")
        return False