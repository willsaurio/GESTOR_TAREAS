
# 📌 Gestor de Tareas (Python + Tkinter)

Un **gestor de tareas de escritorio** desarrollado en **Python 3**, con interfaz gráfica construida en **Tkinter** y **ttkbootstrap**.
El sistema permite **crear, editar, eliminar, guardar y cargar tareas automáticamente**, además de contar con un calendario integrado, notificaciones y soporte de exportación/importación.

---

## 🚀 Características principales

- ✅ **Interfaz gráfica moderna** con `ttkbootstrap`.
- ✅ **Gestión de tareas** (crear, editar, eliminar).
- ✅ **Guardado y carga automática** en formato JSON.
- ✅ **Exportar e importar tareas** en **CSV**.
- ✅ **Fecha de vencimiento** con **calendario integrado** (`tkcalendar`).
- ✅ **Categorías y prioridades** personalizables.
- ✅ **Barra de progreso general** de tareas completadas.
- ✅ **Modo oscuro / claro automático**.
- ✅ **Notificaciones automáticas** al acercarse la fecha límite (`plyer`).
- ✅ **Edición avanzada de tareas** en ventana emergente.
- ✅ **Drag & Drop** para reorganizar tareas (`tkinterdnd2`).
- ✅ **Empaquetado como .exe** para uso como aplicación de escritorio.

---

## 🗂️ Estructura de carpetas

```bash
gestor_tareas/
│── main.py                  # Punto de entrada de la aplicación
│
├── models/                  # Modelos de datos
│   └── tarea.py             # Clase Tarea
│
├── controllers/             # Lógica del negocio
│   └── gestor.py            # Gestor de tareas (CRUD, guardar/cargar, exportar/importar)
│
├── ui/                      # Interfaz gráfica
│   └── app_ui.py            # Ventanas, botones, tablas y formularios
│
├── data/                    # Datos persistentes
│   └── tareas.json          # Archivo con las tareas guardadas
│
└── README.md                # Documentación del proyecto
```

---

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tuusuario/gestor_tareas.git
cd gestor_tareas
```

### 2. Crear un entorno virtual (opcional pero recomendado)

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

📌 Dependencias principales:

- `ttkbootstrap` → interfaz moderna
- `tkcalendar` → calendario
- `plyer` → notificaciones
- `tkinterdnd2` → drag & drop
- `pyinstaller` → empaquetado en .exe

---

## ▶️ Uso

Ejecuta el programa con:

```bash
python main.py
```

---

## 📤 Exportar a .exe (Windows)

Generar ejecutable:

```bash
pyinstaller --noconsole --onefile main.py
```

Con ícono personalizado:

```bash
pyinstaller --noconsole --onefile --icon=icono.ico main.py
```

El archivo estará en la carpeta `dist/`.

---

## 📸 Capturas de pantalla (opcional)

👉 Aquí puedes agregar imágenes de tu aplicación:

- Vista principal.
- Ventana de edición.
- Modo oscuro.
- Calendario de selección de fechas.

---

## 🛠️ Tecnologías utilizadas

- **Python 3.10+**
- **Tkinter / ttkbootstrap** → interfaz gráfica
- **Tkcalendar** → selección de fechas
- **Plyer** → notificaciones
- **TkinterDnD2** → drag & drop
- **PyInstaller** → empaquetado

---

## 📌 Futuras mejoras

- [ ] Integración con **Google Calendar**.
- [ ] Reportes en **PDF/Excel** con estadísticas.
- [ ] Multiusuario con inicio de sesión.
- [ ] Sincronización en la nube.
