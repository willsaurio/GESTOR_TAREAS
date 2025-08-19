# ui/app_ui.py

import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
from ttkbootstrap import Style
from plyer import notification
from datetime import datetime
from models.tarea import Tarea
from controllers.gestor import GestorTareas
from tkcalendar import DateEntry


class AppUI:
    def __init__(self, root):
        self.style = Style(theme="flatly")
        self.root = root
        self.root.title("Gestor de Tareas con Notificaciones")
        self.gestor = GestorTareas()
        self.crear_widgets()
        self.actualizar_tabla()
        self.actualizar_progreso()
        self.verificar_notificaciones()   # 🔔 revisar al iniciar
        self.root.after(60000, self.verificar_notificaciones)  # 🔁 cada 60 segundos

    def crear_widgets(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        # Campos de entrada
        tk.Label(frame, text="Título:").grid(row=0, column=0)
        self.entry_titulo = tk.Entry(frame)
        self.entry_titulo.grid(row=0, column=1)

        tk.Label(frame, text="Descripción:").grid(row=1, column=0)
        self.entry_descripcion = tk.Entry(frame)
        self.entry_descripcion.grid(row=1, column=1)

        tk.Label(frame, text="Prioridad:").grid(row=2, column=0)
        self.combo_prioridad = ttk.Combobox(frame, values=["Alta", "Media", "Baja"])
        self.combo_prioridad.grid(row=2, column=1)

        tk.Label(frame, text="Tiempo estimado (hrs):").grid(row=3, column=0)
        self.entry_tiempo = tk.Entry(frame)
        self.entry_tiempo.grid(row=3, column=1)

        tk.Label(frame, text="Fecha de vencimiento (YYYY-MM-DD):").grid(row=4, column=0)
        self.fecha_entry = DateEntry(frame, date_pattern="yyyy-mm-dd")
        self.fecha_entry.pack(pady=5)
        self.entry_fecha = tk.Entry(frame)
        self.entry_fecha.grid(row=4, column=1)

        tk.Label(frame, text="Categoría:").grid(row=5, column=0)
        self.combo_categoria = ttk.Combobox(frame, values=["Trabajo", "Universidad", "Personal", "Otro"])
        self.combo_categoria.grid(row=5, column=1)

        tk.Button(frame, text="Agregar Tarea", command=self.agregar_tarea).grid(row=6, column=0, columnspan=2, pady=10)

        # Tabla
        self.tree = ttk.Treeview(
            self.root,
            columns=("Descripción", "Prioridad", "Tiempo", "Fecha Vencimiento", "Categoría", "Estado"),
            show='headings'
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(padx=10, pady=10)

        # Botones
        btn_frame = tk.Frame(self.root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Marcar como Completada", command=self.marcar_completada).pack(side=tk.LEFT, padx=5)

    def agregar_tarea(self):
        titulo = self.entry_titulo.get()
        descripcion = self.entry_descripcion.get()
        prioridad = self.combo_prioridad.get()
        tiempo = self.entry_tiempo.get()
        fecha = self.entry_fecha.get()
        categoria = self.combo_categoria.get()

        if not titulo or not prioridad or not tiempo or not fecha or not categoria:
            messagebox.showerror("Error", "Completa todos los campos.")
            return

        tarea = Tarea(titulo, descripcion, prioridad, tiempo, fecha, categoria)
        self.gestor.agregar_tarea(tarea)
        self.actualizar_tabla()

        # limpiar campos
        self.entry_titulo.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)
        self.combo_prioridad.set('')
        self.entry_tiempo.delete(0, tk.END)
        self.entry_fecha.delete(0, tk.END)
        self.combo_categoria.set('')

    def actualizar_tabla(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for tarea in self.gestor.obtener_tareas():
            self.tree.insert(
                "",
                tk.END,
                values=(tarea.descripcion, tarea.prioridad, tarea.tiempo_estimado, tarea.fecha_vencimiento, tarea.categoria, tarea.estado)
            )

    def marcar_completada(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Atención", "Selecciona una tarea.")
            return
        index = self.tree.index(selected_item)
        self.gestor.marcar_completada(index)
        self.actualizar_tabla()

    def verificar_notificaciones(self):
        """Verifica si hay tareas vencidas o próximas a vencer y lanza notificación."""
        hoy = datetime.now().date()
        tareas_alerta = []

        for tarea in self.gestor.tareas:
            try:
                fecha_venc = datetime.strptime(tarea.fecha_vencimiento, "%Y-%m-%d").date()
            except Exception:
                continue  # ignorar si fecha inválida

            if tarea.estado == "Pendiente":
                if fecha_venc < hoy:
                    tareas_alerta.append(f"VENCIDA: {tarea.titulo}")
                elif fecha_venc == hoy:
                    tareas_alerta.append(f"HOY: {tarea.titulo}")

        if tareas_alerta:
            mensaje = "\n".join(tareas_alerta)
            notification.notify(
                title="⏰ Recordatorio de Tareas",
                message=mensaje,
                timeout=10  # duración en segundos
            )

        # Programar nueva verificación cada 60 segundos
        self.root.after(60000, self.verificar_notificaciones)


    def crear_widgets(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(pady=10)

        # Campos de entrada
        ttk.Label(frame, text="Título:").grid(row=0, column=0, sticky="w")
        self.entry_titulo = ttk.Entry(frame)
        self.entry_titulo.grid(row=0, column=1)

        ttk.Label(frame, text="Descripción:").grid(row=1, column=0, sticky="w")
        self.entry_descripcion = ttk.Entry(frame)
        self.entry_descripcion.grid(row=1, column=1)

        ttk.Label(frame, text="Prioridad:").grid(row=2, column=0, sticky="w")
        self.combo_prioridad = ttk.Combobox(frame, values=["Alta", "Media", "Baja"])
        self.combo_prioridad.grid(row=2, column=1)

        ttk.Label(frame, text="Tiempo estimado (hrs):").grid(row=3, column=0, sticky="w")
        self.entry_tiempo = ttk.Entry(frame)
        self.entry_tiempo.grid(row=3, column=1)

        ttk.Label(frame, text="Fecha de vencimiento (YYYY-MM-DD):").grid(row=4, column=0, sticky="w")
        self.entry_fecha = ttk.Entry(frame)
        self.entry_fecha.grid(row=4, column=1)

        ttk.Label(frame, text="Categoría:").grid(row=5, column=0, sticky="w")
        self.combo_categoria = ttk.Combobox(frame, values=["Trabajo", "Universidad", "Personal", "Otro"])
        self.combo_categoria.grid(row=5, column=1)

        ttk.Button(frame, text="Agregar Tarea", command=self.agregar_tarea).grid(row=6, column=0, columnspan=2, pady=10)

        # Tabla de tareas
        self.tree = ttk.Treeview(
            self.root,
            columns=("Descripción", "Prioridad", "Tiempo", "Fecha Vencimiento", "Categoría", "Estado"),
            show='headings'
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(padx=10, pady=10, fill="x")

        # Botones de acción
        btn_frame = ttk.Frame(self.root, padding=10)
        btn_frame.pack()

        ttk.Button(btn_frame, text="Marcar como Completada", command=self.marcar_completada).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Editar Tarea", command=self.editar_tarea).pack(side=tk.LEFT, padx=5)

        # Barra de progreso
        self.progreso = ttk.Progressbar(self.root, length=400, mode="determinate")
        self.progreso.pack(pady=10)

    def agregar_tarea(self):
        titulo = self.entry_titulo.get()
        descripcion = self.entry_descripcion.get()
        prioridad = self.combo_prioridad.get()
        tiempo = self.entry_tiempo.get()
        fecha = self.entry_fecha.get()
        categoria = self.combo_categoria.get()

        if not titulo or not prioridad or not tiempo or not fecha or not categoria:
            messagebox.showerror("Error", "Completa todos los campos.")
            return

        tarea = Tarea(titulo, descripcion, prioridad, tiempo, fecha, categoria)
        self.gestor.agregar_tarea(tarea)
        self.actualizar_tabla()
        self.actualizar_progreso()

        # limpiar
        self.entry_titulo.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)
        self.combo_prioridad.set('')
        self.entry_tiempo.delete(0, tk.END)
        self.entry_fecha.delete(0, tk.END)
        self.combo_categoria.set('')

    def actualizar_tabla(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for tarea in self.gestor.obtener_tareas():
            self.tree.insert(
                "",
                tk.END,
                values=(tarea.descripcion, tarea.prioridad, tarea.tiempo_estimado, tarea.fecha_vencimiento,
                        tarea.categoria, tarea.estado)
            )

    def actualizar_progreso(self):
        total = len(self.gestor.tareas)
        completadas = len([t for t in self.gestor.tareas if t.estado == "Completada"])
        if total > 0:
            self.progreso["value"] = (completadas / total) * 100
        else:
            self.progreso["value"] = 0

    def marcar_completada(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Atención", "Selecciona una tarea.")
            return
        index = self.tree.index(selected_item)
        self.gestor.marcar_completada(index)
        self.actualizar_tabla()
        self.actualizar_progreso()

    def editar_tarea(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Atención", "Selecciona una tarea para editar.")
            return
        index = self.tree.index(selected_item)
        tarea = self.gestor.tareas[index]

        # Ventana emergente
        ventana = Toplevel(self.root)
        ventana.title("Editar Tarea")

        ttk.Label(ventana, text="Título:").grid(row=0, column=0)
        entry_titulo = ttk.Entry(ventana)
        entry_titulo.insert(0, tarea.titulo)
        entry_titulo.grid(row=0, column=1)

        ttk.Label(ventana, text="Descripción:").grid(row=1, column=0)
        entry_descripcion = ttk.Entry(ventana)
        entry_descripcion.insert(0, tarea.descripcion)
        entry_descripcion.grid(row=1, column=1)

        ttk.Label(ventana, text="Prioridad:").grid(row=2, column=0)
        combo_prioridad = ttk.Combobox(ventana, values=["Alta", "Media", "Baja"])
        combo_prioridad.set(tarea.prioridad)
        combo_prioridad.grid(row=2, column=1)

        ttk.Label(ventana, text="Tiempo (hrs):").grid(row=3, column=0)
        entry_tiempo = ttk.Entry(ventana)
        entry_tiempo.insert(0, tarea.tiempo_estimado)
        entry_tiempo.grid(row=3, column=1)

        ttk.Label(ventana, text="Fecha vencimiento:").grid(row=4, column=0)
        entry_fecha = ttk.Entry(ventana)
        entry_fecha.insert(0, tarea.fecha_vencimiento)
        entry_fecha.grid(row=4, column=1)

        ttk.Label(ventana, text="Categoría:").grid(row=5, column=0)
        combo_categoria = ttk.Combobox(ventana, values=["Trabajo", "Universidad", "Personal", "Otro"])
        combo_categoria.set(tarea.categoria)
        combo_categoria.grid(row=5, column=1)

        def guardar_edicion():
            tarea.titulo = entry_titulo.get()
            tarea.descripcion = entry_descripcion.get()
            tarea.prioridad = combo_prioridad.get()
            tarea.tiempo_estimado = entry_tiempo.get()
            tarea.fecha_vencimiento = entry_fecha.get()
            tarea.categoria = combo_categoria.get()

            self.gestor.guardar_tareas()
            self.actualizar_tabla()
            ventana.destroy()

        ttk.Button(ventana, text="Guardar", command=guardar_edicion).grid(row=6, column=0, columnspan=2, pady=10)
        ttk.Button(frame, text="Exportar", command=lambda: self.gestor.exportar_tareas()).pack(side="left")
        ttk.Button(frame, text="Importar", command=lambda: [self.gestor.importar_tareas(), self.actualizar_tabla()]).pack(side="left")

