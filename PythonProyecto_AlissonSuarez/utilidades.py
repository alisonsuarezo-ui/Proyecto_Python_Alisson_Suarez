import json
import os

def cargar_gastos(): #Este modulo para no escribir estas funciones en los demas modulos cada q lo necesite
    # Lee los gastos del archivo JSON y retorna una lista
    try:
        if os.path.exists("gastos.json"):
            with open("gastos.json", "r", encoding="utf-8") as archivo:
                contenido = archivo.read() #Funcion para buscar archivo y leerlo
                if contenido:
                    return json.loads(contenido)
                else:
                    return [] #Retorna la lista
        else:
            return []  #Retorna la lista
    except json.JSONDecodeError:
        print("Advertencia: el archivo estaba corrupto, se creara uno nuevo")
        return [] #Retorna la lista
    except Exception as e:
        print(f"Error al cargar los gastos: {e}")
        return [] #Retorna la lista


def guardar_gastos(lista_gastos):
    # Guarda la lista de gastos en el archivo JSON
    try:
        with open("gastos.json", "w", encoding="utf-8") as archivo:
            json.dump(lista_gastos, archivo, indent=4)
        return True
    except Exception as e:
        print(f"Error al guardar los gastos: {e}")
        return False