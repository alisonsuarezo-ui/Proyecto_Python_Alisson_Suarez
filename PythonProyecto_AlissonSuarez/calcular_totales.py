from datetime import datetime, timedelta
import utilidades 

def calcular_total_gastos():
    # Menu para calcular totales por periodo
    while True:
        print("\n=============================================")
        print("      Calcular Total de Gastos")
        print("=============================================")
        print("Seleccione el periodo de calculo:\n")
        print("1. Calcular total diario")
        print("2. Calcular total semanal")
        print("3. Calcular total mensual")
        print("4. Regresar al menu principal")
        print("=============================================")
        
        try:
            opcion = input("\nSeleccione una opcion: ")
            
            if opcion == "1":
                calcular_diario()
            elif opcion == "2":
                calcular_semanal()
            elif opcion == "3":
                calcular_mensual()
            elif opcion == "4":
                print("\nRegresando al menu principal...")
                break
            else:
                print("\nOpcion no valida")
        
        except Exception as e:
            print(f"\nOcurrio un error: {e}")
        
        if opcion in ["1", "2", "3"]:
            input("\nPresione ENTER para continuar...")


def calcular_diario():
    # Calcula el total de gastos del dia actual
    gastos = utilidades.cargar_gastos()
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")
    
    gastos_hoy = []
    for gasto in gastos:
        if gasto['fecha'] == fecha_hoy:
            gastos_hoy.append(gasto)
    
    mostrar_resultado("DIARIO", fecha_hoy, gastos_hoy)


def calcular_semanal():
    # Calcula el total de gastos de los ultimos 7 dias
    gastos = utilidades.cargar_gastos()
    fecha_hoy = datetime.now()
    fecha_hace_7_dias = (fecha_hoy - timedelta(days=7)).strftime("%Y-%m-%d")
    fecha_hoy_str = fecha_hoy.strftime("%Y-%m-%d")
    
    gastos_semana = [] #Funcion SOLO para gastos semanales
    for gasto in gastos:
        if fecha_hace_7_dias <= gasto['fecha'] <= fecha_hoy_str:
            gastos_semana.append(gasto)
    
    periodo = f"{fecha_hace_7_dias} al {fecha_hoy_str}" #convierte en texto y nos da el periodo entre las fechas
    mostrar_resultado("SEMANAL", periodo, gastos_semana)


def calcular_mensual():
    # Calcula el total de gastos de los ultimos 30 dias
    gastos = utilidades.cargar_gastos() #Define cada rango que vamos a necesitar (diario-semanal-mensual)
    fecha_hoy = datetime.now()
    fecha_hace_30_dias = (fecha_hoy - timedelta(days=30)).strftime("%Y-%m-%d")#Timedelta para calcular el periodo
    fecha_hoy_str = fecha_hoy.strftime("%Y-%m-%d")
    
    gastos_mes = []
    for gasto in gastos:
        if fecha_hace_30_dias <= gasto['fecha'] <= fecha_hoy_str:
            gastos_mes.append(gasto)
    
    periodo = f"{fecha_hace_30_dias} al {fecha_hoy_str}" 
    mostrar_resultado("MENSUAL", periodo, gastos_mes)


def mostrar_resultado(tipo, periodo, gastos_filtrados):
    # Muestra el resultado del calculo con detalles por categoria
    print("\n=============================================")
    print(f"       TOTAL {tipo}")
    print("=============================================")
    print(f"Periodo: {periodo}\n")
    
    if len(gastos_filtrados) == 0:
        print("No hay gastos registrados en este periodo")
        print("=============================================")
        return
    
    # Calcular total general
    total_general = 0
    for gasto in gastos_filtrados:
        total_general += gasto['monto']
    
    # Calcular totales por categoria
    categorias = {}
    for gasto in gastos_filtrados:
        cat = gasto['categoria']
        if cat in categorias:
            categorias[cat] += gasto['monto']
        else:
            categorias[cat] = gasto['monto']
    
    # Mostrar desglose por categoria
    print("Desglose por categoria:")
    print("-" * 45)
    for categoria in categorias:
        monto = categorias[categoria]
        porcentaje = (monto / total_general) * 100
        print(f"  {categoria}: ${monto:,.2f} ({porcentaje:.1f}%)")
    
    print("-" * 45)
    print(f"  TOTAL GENERAL: ${total_general:,.2f}")
    print("=============================================")