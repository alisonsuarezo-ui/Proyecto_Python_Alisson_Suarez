from datetime import datetime, timedelta
import json
import utilidades

def generar_reporte_gastos():
    # Menu para generar reportes por tiempo
    while True:
        print("\n=============================================")
        print("       Generar Reporte de Gastos")
        print("=============================================")
        print("Seleccione el tipo de reporte:\n")
        print("1. Reporte diario")
        print("2. Reporte semanal")
        print("3. Reporte mensual")
        print("4. Regresar al menu principal")
        print("=============================================")
        
        try:
            opcion = input("\nSeleccione una opcion: ")
            
            if opcion == "1":
                crear_reporte_diario()
            elif opcion == "2":
                crear_reporte_semanal()
            elif opcion == "3":
                crear_reporte_mensual()
            elif opcion == "4":
                print("\nRegresando al menu principal...")
                break
            else:
                print("\nOpcion no valida")
        
        except Exception as e:
            print(f"\nOcurrio un error: {e}")
        
        if opcion in ["1", "2", "3"]: #Enter para las opciones 123 porque queremos continuar usandolas
            input("\nPresione ENTER para continuar...")


def crear_reporte_diario():
    # Genera reporte de gastos del dia actual
    gastos = utilidades.cargar_gastos()
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")
    
    gastos_filtrados = [] #Aqui agregamos los gastos en una lista
    for gasto in gastos: 
        if gasto['fecha'] == fecha_hoy:
            gastos_filtrados.append(gasto)
    
    procesar_reporte("diario", fecha_hoy, gastos_filtrados)


def crear_reporte_semanal():
    # Genera reporte de gastos de los ultimos 7 dias
    gastos = utilidades.cargar_gastos()
    fecha_hoy = datetime.now()
    fecha_hace_7_dias = (fecha_hoy - timedelta(days=7)).strftime("%Y-%m-%d")
    fecha_hoy_str = fecha_hoy.strftime("%Y-%m-%d")
    
    gastos_filtrados = [] #Gastos guardados para volver a usarlos
    for gasto in gastos:
        if fecha_hace_7_dias <= gasto['fecha'] <= fecha_hoy_str: #linea para saber los gastos dependiendo de la fecha
            gastos_filtrados.append(gasto)
    
    nombre_periodo = f"{fecha_hace_7_dias}_al_{fecha_hoy_str}" #Periodo de tiempo (de que dia a q dia va)
    procesar_reporte("semanal", nombre_periodo, gastos_filtrados)


def crear_reporte_mensual():
    # Genera reporte de gastos de los ultimos 30 dias
    gastos = utilidades.cargar_gastos()
    fecha_hoy = datetime.now()
    fecha_hace_30_dias = (fecha_hoy - timedelta(days=30)).strftime("%Y-%m-%d")
    fecha_hoy_str = fecha_hoy.strftime("%Y-%m-%d")
    
    gastos_filtrados = []
    for gasto in gastos:
        if fecha_hace_30_dias <= gasto['fecha'] <= fecha_hoy_str:
            gastos_filtrados.append(gasto)
    
    nombre_periodo = f"{fecha_hace_30_dias}_al_{fecha_hoy_str}"
    procesar_reporte("mensual", nombre_periodo, gastos_filtrados)


def procesar_reporte(tipo, periodo, gastos_filtrados):
    # Procesa el reporte y pregunta que hacer con el
    if len(gastos_filtrados) == 0:
        print(f"\nNo hay gastos registrados para el reporte {tipo}")
        return
    
    # Calcular totales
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
    
    # Crear estructura del reporte
    reporte = {
        "tipo_reporte": tipo,
        "periodo": periodo,
        "fecha_generacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_gastos": total_general,
        "total_por_categoria": categorias,
        "cantidad_gastos": len(gastos_filtrados),
        "gastos_detallados": gastos_filtrados
    }
    
    # Preguntar que hacer con el reporte
    print("\nDesea ver el reporte en pantalla o guardarlo en archivo?")
    print("1. Ver en pantalla")
    print("2. Guardar en archivo JSON")
    print("3. Ambos")
    
    opcion = input("\nSeleccione una opcion: ")
    
    if opcion == "1" or opcion == "3":
        mostrar_reporte_pantalla(reporte)
    
    if opcion == "2" or opcion == "3":
        guardar_reporte_archivo(reporte, tipo, periodo)


def mostrar_reporte_pantalla(reporte):
    # Muestra el reporte en pantalla
    print("\n" + "=" * 50)
    print(f"       REPORTE {reporte['tipo_reporte'].upper()}")
    print("=" * 50)
    print(f"Periodo: {reporte['periodo']}")
    print(f"Generado: {reporte['fecha_generacion']}")
    print(f"Cantidad de gastos: {reporte['cantidad_gastos']}")
    print("\n" + "-" * 50)
    print("Totales por categoria:")
    print("-" * 50)
    
    for categoria in reporte['total_por_categoria']:
        monto = reporte['total_por_categoria'][categoria]
        porcentaje = (monto / reporte['total_gastos']) * 100
        print(f"  {categoria}: ${monto:,.2f} ({porcentaje:.1f}%)")
    
    print("-" * 50)
    print(f"  TOTAL GENERAL: ${reporte['total_gastos']:,.2f}")
    print("=" * 50)


def guardar_reporte_archivo(reporte, tipo, periodo):
    # Guarda el reporte en un archivo JSON
    try:
        nombre_archivo = f"reporte_{tipo}_{periodo}.json"
        
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            json.dump(reporte, archivo, indent=4)
        
        print(f"\nReporte guardado exitosamente en: {nombre_archivo}")
    
    except Exception as e:
        print(f"\nError al guardar el reporte: {e}")