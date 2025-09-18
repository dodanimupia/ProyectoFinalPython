import os
import random
import json
from datetime import datetime

ARCHIVO_TAREAS = "tareas.json"

def generar_id_unico():
    existentes = set()

    if os.path.exists(ARCHIVO_TAREAS):
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
            try:
                tareas = json.load(f)
                for tarea in tareas:
                    existentes.add(tarea["id"])
            except json.JSONDecodeError:
                tareas = []

    while True:
        nuevo_id = str(random.randint(100000, 999999))
        if nuevo_id not in existentes:
            return nuevo_id

def crear_tarea():
    descripcion = input("Descripción de la tarea: ")
    prioridad = input("Prioridad (Alta, Media, Baja): ")
    categoria = input("Categoría (Trabajo, Personal, Otro): ")

    hora_creacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    while True:
        fecha_limite = input("Fecha límite (YYYY-MM-DD): ")

        try:
            fecha_limite_dt = datetime.strptime(fecha_limite, "%Y-%m-%d")
            if fecha_limite_dt.date() < datetime.now().date():
                print("La fecha límite no puede ser anterior a hoy. Intenta de nuevo.")
            else:
                break 
        except ValueError:
            print("\nFormato de fecha inválido. Usa YYYY-MM-DD.")

    tarea_id = generar_id_unico()

    tarea = {
        "id": tarea_id,
        "descripcion": descripcion,
        "fecha_limite": fecha_limite,
        "prioridad": prioridad,
        "categoria": categoria,
        "hora_creacion": hora_creacion 
    }

    if os.path.exists(ARCHIVO_TAREAS):
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
            try:
                tareas = json.load(f)
            except json.JSONDecodeError:
                tareas = []
    else:
        tareas = []
        
    tareas.append(tarea)

    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=4, ensure_ascii=False)

    print(f"\nTarea creada con éxito. ID: {tarea_id}")
    print(f"Creada el: {hora_creacion}")
    print(f"Fecha límite: {fecha_limite}")

def leer_tareas(filtro=None, ordenar_por=None):
    if not os.path.exists(ARCHIVO_TAREAS):
        print("\nNo hay tareas registradas.")
        return

    with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
        try:
            tareas = json.load(f)
        except json.JSONDecodeError:
            print("\nNo hay tareas registradas.")
            return

    if filtro:
        clave, valor = filtro
        tareas = [t for t in tareas if t[clave].lower() == valor.lower()]

    if ordenar_por:
        if ordenar_por == "fecha_limite":
            tareas.sort(key=lambda x: datetime.strptime(x["fecha_limite"], "%Y-%m-%d"))
        else:
            tareas.sort(key=lambda x: x[ordenar_por].lower())

    print(f"\n\nTotal de tareas encontradas: {len(tareas)}\n")
    
    for t in tareas:
        fecha_limite_dt = datetime.strptime(t["fecha_limite"], "%Y-%m-%d")
        hoy = datetime.now().date()
        dias_restantes = (fecha_limite_dt.date() - hoy).days

    for t in tareas:
        print(f"""
---------------------------------------------

ID: {t['id']}
Descripción: {t['descripcion']}
Fecha límite: {t['fecha_limite']}  (faltan {dias_restantes} días)
Prioridad: {t['prioridad']}
Categoría: {t['categoria']}
Hora de creación: {t['hora_creacion']}

---------------------------------------------
        """)
        
def leer_tareas_por_vencimiento():
    if not os.path.exists(ARCHIVO_TAREAS):
        print("No hay tareas registradas.")
        return

    with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
        try:
            tareas = json.load(f)
        except json.JSONDecodeError:
            print("No hay tareas registradas.")
            return

    if not tareas:
        print("No hay tareas registradas.")
        return

    tareas.sort(key=lambda t: datetime.strptime(t["fecha_limite"], "%Y-%m-%d"))

    print(f"\nTareas ordenadas por vencimiento (total: {len(tareas)})\n")

    for t in tareas:
        fecha_limite_dt = datetime.strptime(t["fecha_limite"], "%Y-%m-%d")
        ahora = datetime.now()
        diferencia = fecha_limite_dt - ahora

        if diferencia.total_seconds() > 0:
            dias = diferencia.days
            horas = diferencia.seconds // 3600
            minutos = (diferencia.seconds % 3600) // 60
            tiempo_restante = f"{dias}d {horas}h {minutos}m"
        else:
            tiempo_restante = "LA TAREA ESTÁ VENCIDA"

        print(f"""
ID: {t['id']}
Descripción: {t['descripcion']}
Fecha límite: {t['fecha_limite']}  (restante: {tiempo_restante})
Prioridad: {t['prioridad']}
Categoría: {t['categoria']}
Hora de creación: {t['hora_creacion']}
---------------------------------------------
        """)