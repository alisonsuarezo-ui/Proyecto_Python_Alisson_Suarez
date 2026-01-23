import registrar_gastos
import listar_gastos 
import calcular_totales 
import generar_reporte 

def menu_principal():
    # Menu principal del simulador
    while True:
        #opciones del menu
        print("\n=============================================")
        print("     Simulador de Gasto Diario")
        print("=============================================")
        print("Seleccione una opcion:\n")
        print("1. Registrar nuevo gasto")
        print("2. Listar gastos")
        print("3. Calcular total de gastos")
        print("4. Generar reporte de gastos")
        print("5. Salir")
        print("=============================================")
        
        try:
            opcion = input("\nSeleccione una opcion: ")
            #llamados de funciones para cada opcion
            if opcion == "1":
                registrar_gastos.registrar_nuevo_gasto()
            
            elif opcion == "2":
                listar_gastos.listar_gastos()
            
            elif opcion == "3":
                calcular_totales.calcular_total_gastos()
            
            elif opcion == "4":
                generar_reporte.generar_reporte_gastos()
            
            elif opcion == "5": #finalizacion del programa
                confirmacion = input("\nDesea salir del programa? (S/N): ").capitalize()
                if confirmacion == "S":
                    print("\n=============================================")
                    print("  Gracias por usar el simulador")
                    print("         Hasta pronto")
                    print("=============================================\n")
                    break
                elif confirmacion == "N":
                    continue
                else:
                    print("\nOpcion no valida, regresando al menu...")
            
            else:
                print("\nOpcion no valida, seleccione del 1 al 5")
        
        except Exception as e:
            print(f"\nOcurrio un error: {e}")


# Ejecutar el programa
if __name__ == "__main__": #Ejecuta desde el menu
    menu_principal()