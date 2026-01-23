from datetime import datetime
import utilidades

def registrar_nuevo_gasto():
    # Funcion para registrar un nuevo gasto
    print("\n=============================================")
    print("        Registrar Nuevo Gasto")
    print("=============================================")
    print("Ingrese la informacion del gasto:\n")
    
    try:
        # Solicitar monto
        while True:
            try:
                monto = float(input("- Monto del gasto: "))
                if monto <= 0:
                    print("El monto debe ser mayor a cero")
                    continue
                break
            except ValueError:
                print("Debe ingresar un numero valido")
        
        # Solicitar categoria
        categoria = input("- Categoria (ej. comida, transporte, entretenimiento, otros): ").lower()
        
        # Solicitar descripcion
        descripcion = input("- Descripcion (opcional): ")
        if not descripcion:
            descripcion = "sin descripcion"
        
        print("\n=============================================")
        
        # Confirmar guardado
        opcion = input("Ingrese 'S' para guardar o 'C' para cancelar: ").capitalize()
        
        if opcion == "S":
            # Obtener fecha actual
            fecha_actual = datetime.now().strftime("%Y-%m-%d")
            
            # Crear diccionario del nuevo gasto
            nuevo_gasto = {
                "monto": monto,
                "categoria": categoria,
                "descripcion": descripcion,
                "fecha": fecha_actual
            }
            
            # Cargar gastos existentes
            gastos = utilidades.cargar_gastos()
            
            # Agregar el nuevo gasto
            gastos.append(nuevo_gasto)
            
            # Guardar en el JSON
            if utilidades.guardar_gastos(gastos):
                print("\nGasto registrado exitosamente")
            else:
                print("\nNo se pudo guardar el gasto")
        
        elif opcion == "C":
            print("\nRegistro cancelado")
        else:
            print("\nOpcion no valida, registro cancelado")
    
    except Exception as e:
        print(f"\nOcurrio un error: {e}")
    
    input("\nPresione ENTER para continuar...")