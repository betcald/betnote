# BETNOTE v2.0 - Release

## Archivos incluidos

### Código fuente
- `main.py` - Aplicación principal con interfaz gráfica
- `database.py` - Módulo de base de datos y gestión de archivos
- `launcher.py` - Lanzador automático con entorno virtual
- `requirements.txt` - Dependencias Python

### Scripts de ejecución
- `run.sh` - Ejecutar la aplicación (Linux)
- `install.sh` - Instalar acceso directo en el menú
- `uninstall.sh` - Desinstalar acceso directo

### Scripts de AppImage
- `build_appimage_complete.sh` - Construir AppImage completo
- `create_appimage.sh` - Script alternativo de construcción

### Estructura AppImage
- `appimage_build/` - Directorio con archivos necesarios para construir el AppImage

### Documentación
- `README.md` - Documentación general
- `APPIMAGE_README.md` - Instrucciones para usuarios del AppImage
- `BUILD_APPIMAGE.md` - Guía de construcción del AppImage

## Compatibilidad

El AppImage funciona en:
- ✅ Ubuntu 18.04+
- ✅ Debian 10+
- ✅ Fedora 30+
- ✅ Arch Linux
- ✅ CentOS 8+
- ✅ Cualquier distribución Linux moderna de 64 bits con FUSE

## Requisitos del sistema

### Para ejecutar desde código fuente:
- Python 3.6 o superior
- tkinter (generalmente incluido en Python)
- pip

### Para ejecutar el AppImage:
- Linux de 64 bits
- FUSE (libfuse2) - generalmente preinstalado

## Instalación

### Opción 1: AppImage (Recomendado)
1. Descarga `BETNOTE-x86_64.AppImage` desde Releases
2. `chmod +x BETNOTE-x86_64.AppImage`
3. `./BETNOTE-x86_64.AppImage`

### Opción 2: Desde código fuente
1. Clona o descarga este repositorio
2. `cd betnote-release`
3. `./run.sh`

## Construcción del AppImage

Para construir tu propio AppImage:
```bash
cd betnote-release
./build_appimage_complete.sh
```

El AppImage se creará como: `BETNOTE-x86_64.AppImage`

## Licencia

Este proyecto es de código abierto.
