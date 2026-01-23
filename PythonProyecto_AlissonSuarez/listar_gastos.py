from datetime import datetime
import utilidades 

def listar_gastos():
    # Menu para listar gastos con diferentes filtros
    while True:
        print("\n=============================================")
        print("            Listar Gastos")
        print("=============================================")
        print("Seleccione una opcion para filtrar los gastos:\n")
        print("1. Ver todos los gastos")
        print("2. Filtrar por categoria")
        print("3. Filtrar por rango de fechas")
        print("4. Regresar al menu principal")
        print("=============================================")
        
        try:
            opcion = input("\nSeleccione una opcion: ")
            
            if opcion == "1":
                ver_todos_los_gastos()
            elif opcion == "2":
                filtrar_por_categoria()
            elif opcion == "3":
                filtrar_por_fechas()
            elif opcion == "4":
                print("\nRegresando al menu principal...")
                break
            else:
                print("\nOpcion no valida")
        
        except Exception as e:
            print(f"\nOcurrio un error: {e}")
        
        if opcion in ["1", "2", "3"]:
            input("\nPresione ENTER para continuar...")


def ver_todos_los_gastos():
    # Muestra todos los gastos registrados
    gastos = utilidades.cargar_gastos()
    
    if len(gastos) == 0: #Len toma decisiones sobre los gastos
        print("\nNo hay gastos registrados")
        return #se devuelve el programa
    
    print("\n=============================================")
    print("          TODOS LOS GASTOS")
    print("=============================================\n")
    
    total = 0
    for i, gasto in enumerate(gastos, 1): #Funcion para el total de todos los gastos
        print(f"Gasto #{i}")
        print(f"  Fecha: {gasto['fecha']}")
        print(f"  Categoria: {gasto['categoria']}")
        print(f"  Monto: ${gasto['monto']:,.2f}")
        print(f"  Descripcion: {gasto['descripcion']}")
        print("-" * 45)
        total += gasto['monto']
    
    print(f"\nTOTAL: ${total:,.2f}")
    print("=============================================")


def filtrar_por_categoria():
    # Filtra y muestra gastos por categoria
    gastos = utilidades.cargar_gastos()
    
    if len(gastos) == 0:
        print("\nNo hay gastos registrados")
        return
    
    categoria_buscar = input("\nIngrese la categoria a buscar: ").lower()
    
    gastos_filtrados = []
    for gasto in gastos:
        if gasto['categoria'] == categoria_buscar:
            gastos_filtrados.append(gasto)
    
    if len(gastos_filtrados) == 0:
        print(f"\nNo se encontraron gastos en la categoria '{categoria_buscar}'")
        return
    
    print("\n=============================================")
    print(f"     GASTOS - Categoria: {categoria_buscar}")
    print("=============================================\n")
    
    total = 0 #Calcula el total de lo que esta guardado en el json
    for i, gasto in enumerate(gastos_filtrados, 1): #recorre una lista de gastos y los muestra en pantalla
        print(f"Gasto #{i}")
        print(f"  Fecha: {gasto['fecha']}")
        print(f"  Monto: ${gasto['monto']:,.2f}")
        print(f"  Descripcion: {gasto['descripcion']}")
        print("-" * 45)
        total += gasto['monto']
    
    print(f"\nTOTAL en '{categoria_buscar}': ${total:,.2f}")
    print("=============================================")


def filtrar_por_fechas():
    # Filtra y muestra gastos por rango de fechas
    gastos = utilidades.cargar_gastos()
    
    if len(gastos) == 0:
        print("\nNo hay gastos registrados")
        return # Retorna al menu 
    
    print("\nIngrese el rango de fechas (formato YYYY-MM-DD):")
    
    try:
        fecha_inicio = input("- Fecha de inicio: ")
        fecha_fin = input("- Fecha de fin: ")
        
        # Validar formato de fechas
        datetime.strptime(fecha_inicio, "%Y-%m-%d")
        datetime.strptime(fecha_fin, "%Y-%m-%d")
        
        gastos_filtrados = []
        for gasto in gastos:
            if fecha_inicio <= gasto['fecha'] <= fecha_fin:
                gastos_filtrados.append(gasto)
        
        if len(gastos_filtrados) == 0:
            print(f"\nNo se encontraron gastos entre {fecha_inicio} y {fecha_fin}")
            return
        
        print("\n=============================================")
        print(f"  GASTOS del {fecha_inicio} al {fecha_fin}")
        print("=============================================\n")
        
        total = 0
        for i, gasto in enumerate(gastos_filtrados, 1):
            print(f"Gasto #{i}")
            print(f"  Fecha: {gasto['fecha']}")
            print(f"  Categoria: {gasto['categoria']}")
            print(f"  Monto: ${gasto['monto']:,.2f}")
            print(f"  Descripcion: {gasto['descripcion']}")
            print("-" * 45)
            total += gasto['monto']
        
        print(f"\nTOTAL: ${total:,.2f}")
        print("=============================================")
    
    except ValueError:
        print("\nFormato de fecha invalido. Use YYYY-MM-DD")
    except Exception as e:
        print(f"\nOcurrio un error: {e}")