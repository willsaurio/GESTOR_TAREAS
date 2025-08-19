# controllers/gestor.py

import json
import os
import csv
from models.tarea import Tarea

class GestorTareas:
    def exportar_tareas(self, archivo="tareas.csv"):
        with open(archivo, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Título", "Descripción", "Prioridad", "Tiempo", "Fecha Vencimiento", "Categoría", "Estado"])
        for tarea in self.tareas:
            writer.writerow([
                tarea.titulo,
                tarea.descripcion,
                tarea.prioridad,
                tarea.tiempo_estimado,
                tarea.fecha_vencimiento,
                tarea.categoria,
                tarea.estado
            ])

    def importar_tareas(self, archivo="tareas.csv"):
        with open(archivo, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.tareas.append(
                    Tarea(
                        row["Título"],
                        row["Descripción"],
                        row["Prioridad"],
                        row["Tiempo"],
                        row["Fecha Vencimiento"],
                        row["Categoría"],
                        row["Estado"]
                    )
                )
        self.guardar_tareas()
    
    def __init__(self):
        self.tareas = []
        self.archivo = "data/tareas.json"
        self.cargar_tareas()

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)
        self.guardar_tareas()

    def obtener_tareas(self):
        return self.tareas

    def marcar_completada(self, indice):
        self.tareas[indice].estado = "Completada"
        self.guardar_tareas()

    def guardar_tareas(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump([t.__dict__ for t in self.tareas], f, indent=4, ensure_ascii=False)

    def cargar_tareas(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
                for t in datos:
                    self.tareas.append(
                        Tarea(
                            t["titulo"],
                            t["descripcion"],
                            t["prioridad"],
                            t["tiempo_estimado"],
                            t["fecha_vencimiento"],
                            t["categoria"],
                            t["estado"]
                        )
                    )
