# models/tarea.py

class Tarea:
    def __init__(self, titulo, descripcion, prioridad, tiempo_estimado,fecha_vencimiento,categoria , estado='Pendiente'):
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.tiempo_estimado = tiempo_estimado
        self.fecha_vencimiento = fecha_vencimiento
        self.categoria = categoria
        self.estado = estado
