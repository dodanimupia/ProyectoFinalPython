from creartarea import crear_tarea, leer_tareas, leer_tareas_por_vencimiento
from actualizar_tarea import actualizartarea
from eliminar_tarea import eliminar_tarea

if __name__ == "__main__":
    while True:
        print("\n---------------------------------")
        print("\n   MENU - GESTOR DE TAREAS")
        print("\n1. Crear tarea")
        print("2. Ver todas las tareas")
        print("3. Filtrar por categoría")
        print("4. Ordenar por fecha")
        print("5. Actualizar tarea existente")
        print("6. Tareas Clasificadas por Prioridad")
        print("7. Eliminar tarea existente")
        print("8. Salir")
        
        print("\n---------------------------------")

        opcion = input("\nElige una opción: ")

        if opcion == "1":
            crear_tarea()
        elif opcion == "2":
            leer_tareas()
        elif opcion == "3":
            categoria = input("Ingresa la categoría a filtrar: ").strip()
            leer_tareas(filtro=("categoria", categoria))
        elif opcion == "4":
            leer_tareas_por_vencimiento()
        elif opcion == "5":
            actualizartarea()
        elif opcion == "6":
            prioridad = input("Ingresa la categoría a filtrar por prioridad: ").strip()
            leer_tareas(filtro=("prioridad", prioridad))
        elif opcion == "7":
            eliminar_tarea()
        elif opcion == "8":
            print("Saliendo del gestor de tareas...")
            break
        else:
            print("Opción inválida.")
            
            
#PONER CUANTAS TAREAS HAY EXISTENTES