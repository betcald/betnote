# 📝 BETNOTE - Aplicación de Notas Estilo Google Keep

BETNOTE es una aplicación de notas con interfaz moderna y atractiva inspirada en Google Keep. Totalmente autónoma, crea su propio entorno virtual e instala dependencias automáticamente.

## ✨ Características

- 🎨 **12 colores** para personalizar tus notas
- 🔍 **Búsqueda en tiempo real** de notas
- 📱 **Diseño responsive** tipo tarjetas
- 💾 **Base de datos SQLite** persistente
- ⚡ **Totalmente autónoma** - se configura sola
- 🐧 **Compatible con Linux** (y Windows)

## 🚀 Instalación y Uso

### Opción 1: Ejecutar directamente (Recomendado)

```bash
./run.sh
```

La primera vez que ejecutes la aplicación:
1. ✅ Verificará que Python 3 esté instalado
2. 🔄 Creará automáticamente un entorno virtual
3. 📦 Instalará todas las dependencias necesarias
4. 🚀 Iniciará la aplicación

### Opción 2: Usar Python directamente

```bash
python3 launcher.py
```

### Opción 3: Instalar en el menú de aplicaciones

```bash
./install.sh
```

Esto creará un acceso directo en tu menú de aplicaciones para acceder fácilmente.

## 📁 Estructura del Proyecto

```
pythoncrud/
├── launcher.py          # Lanzador autónomo
├── run.sh               # Script de ejecución para Linux
├── install.sh           # Instalador de acceso directo
├── uninstall.sh         # Desinstalador
├── main.py              # Aplicación principal
├── database.py          # Módulo de base de datos
├── requirements.txt     # Dependencias
├── .venv/               # Entorno virtual (creado automáticamente)
└── notes.db             # Base de datos SQLite (creada automáticamente)
```

## 🎯 Funcionalidades

### Gestión de Notas
- ✅ **Crear** notas con título y contenido
- ✏️ **Editar** notas existentes
- 🗑️ **Eliminar** notas
- 🎨 **Cambiar colores** (12 opciones disponibles)

### Colores Disponibles
- ⚪ Blanco
- 🔴 Rojo
- 🟠 Naranja
- 🟡 Amarillo
- 🟢 Verde
- 🔵 Turquesa
- 💙 Azul claro
- 💙 Azul oscuro
- 💜 Morado
- 💗 Rosa
- 🟤 Marrón
- ⚫ Gris

### Características Adicionales
- 🔍 Búsqueda de notas por título o contenido
- 📅 Fecha de creación y última modificación
- 🖱️ Interfaz intuitiva con tarjetas
- 📜 Scroll infinito

## 🛠️ Requisitos

- Python 3.6 o superior
- tkinter (generalmente incluido en Python)

### Instalar Python 3 en Linux

**Debian/Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-venv python3-tk
```

**Fedora:**
```bash
sudo dnf install python3 python3-virtualenv python3-tkinter
```

**Arch Linux:**
```bash
sudo pacman -S python python-virtualenv tk
```

## 🧹 Desinstalación

Para eliminar el acceso directo del menú:
```bash
./uninstall.sh
```

Para eliminar completamente la aplicación, simplemente borra la carpeta del proyecto.

## 🐛 Solución de Problemas

### "python3: command not found"
Instala Python 3 siguiendo las instrucciones de tu distribución Linux.

### Error de permisos
Si los scripts no ejecutan, dales permisos:
```bash
chmod +x run.sh install.sh uninstall.sh launcher.py
```

### Error al crear el entorno virtual
Asegúrate de tener el paquete `python3-venv` instalado.

## 📝 Notas

- Las notas se guardan automáticamente en `notes.db`
- El entorno virtual se crea en la carpeta `.venv`
- No se requieren permisos de administrador (sudo)

## 📄 Licencia

Este proyecto es de código abierto. Siéntete libre de usarlo y modificarlo.

---

**¡Disfruta tomando notas!** 🎉
