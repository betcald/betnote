# 📁 Estructura del repositorio BETNOTE

## Archivos para subir a GitHub

Este directorio contiene todos los archivos necesarios para publicar BETNOTE:

### 📄 Código fuente principal
- `main.py` - Aplicación principal (interfaz gráfica, notas, editor)
- `database.py` - Módulo de base de datos SQLite y gestión de archivos
- `launcher.py` - Lanzador automático con entorno virtual
- `requirements.txt` - Dependencias: ttkbootstrap, Pillow

### 🔧 Scripts de ejecución
- `run.sh` - Ejecutar BETNOTE desde código fuente (Linux)
- `install.sh` - Instalar acceso directo en el menú de aplicaciones
- `uninstall.sh` - Desinstalar acceso directo
- Todos los scripts tienen permisos de ejecución

### 📦 Scripts de construcción AppImage
- `build_appimage_complete.sh` - Construir AppImage con todas las dependencias
- `create_appimage.sh` - Script alternativo más simple
- `appimage_build/` - Estructura de archivos necesaria para el AppImage:
  - `AppRun` - Punto de entrada del AppImage
  - `betnote.desktop` - Archivo .desktop
  - `betnote.svg` - Icono de la aplicación
  - `usr/share/applications/betnote.desktop` - .desktop para el sistema
  - `usr/share/icons/hicolor/256x256/apps/betnote.svg` - Icono del sistema

### 📚 Documentación
- `README.md` - Documentación general del proyecto
- `APPIMAGE_README.md` - Instrucciones para usuarios del AppImage
- `BUILD_APPIMAGE.md` - Guía completa de construcción del AppImage
- `COMPATIBILITY.md` - Verificación de compatibilidad con Linux
- `RELEASE_NOTES.md` - Notas de la versión 2.0

### ⚙️ Configuración
- `.gitignore` - Archivos a ignorar por Git:
  - Entornos virtuales (.venv/)
  - Bases de datos (*.db)
  - Archivos adjuntos (attachments/)
  - Archivos de prueba (test_files/)
  - AppImages compilados (*.AppImage)
  - Caché de Python (__pycache__/)

## ✅ Lista de verificación antes de publicar

### Código fuente
- [x] main.py - Actualizado y funcionando
- [x] database.py - Actualizado y funcionando
- [x] launcher.py - Actualizado y funcionando
- [x] requirements.txt - Dependencias correctas

### Scripts
- [x] run.sh - Probado en Arch Linux
- [x] install.sh - Listo para usar
- [x] uninstall.sh - Listo para usar
- [x] build_appimage_complete.sh - Probado y funcionando

### AppImage
- [x] appimage_build/AppRun - Configurado correctamente
- [x] appimage_build/betnote.desktop - Metadata correcta
- [x] appimage_build/betnote.svg - Icono incluido

### Documentación
- [x] README.md - Completo y actualizado
- [x] APPIMAGE_README.md - Instrucciones claras
- [x] BUILD_APPIMAGE.md - Pasos detallados
- [x] COMPATIBILITY.md - Información de compatibilidad
- [x] RELEASE_NOTES.md - Notas de versión

### Limpieza
- [x] Sin archivos de base de datos (*.db)
- [x] Sin archivos adjuntos (attachments/)
- [x] Sin archivos de prueba (test_files/)
- [x] Sin entorno virtual (.venv/)
- [x] Sin caché de Python (__pycache__/)
- [x] Sin AppImage compilado (*.AppImage)

## 🚀 Instrucciones para publicar en GitHub

### 1. Preparar el repositorio

```bash
# Crear nuevo directorio para el repositorio
mkdir betnote-repo
cd betnote-repo

# Copiar todos los archivos desde betnote-release
cp -r /ruta/a/betnote-release/* .

# Inicializar repositorio Git
git init
git add .
git commit -m "Initial commit: BETNOTE v2.0"
```

### 2. Crear repositorio en GitHub

1. Ve a https://github.com/new
2. Nombre: `betnote`
3. Descripción: "Aplicación de notas estilo Google Keep para Linux"
4. Público o privado según prefieras
5. No inicializar con README (ya lo tenemos)
6. Crear repositorio

### 3. Subir código

```bash
# Agregar remoto (reemplaza TU_USUARIO con tu nombre de usuario)
git remote add origin https://github.com/TU_USUARIO/betnote.git
git branch -M main
git push -u origin main
```

### 4. Crear Release con AppImage

1. Ve a tu repositorio en GitHub
2. Click en "Releases" (lado derecho)
3. Click "Create a new release"
4. Tag: `v2.0`
5. Título: "BETNOTE v2.0 - Primera versión estable"
6. Descripción: Copia contenido de `RELEASE_NOTES.md`
7. Adjuntar binarios: Selecciona `BETNOTE-x86_64.AppImage`
8. Publicar release

## 📝 Notas importantes

- El AppImage **NO** está incluido en este repositorio (está en .gitignore)
- Los usuarios deben construirlo o descargarlo desde Releases
- Los datos del usuario se guardan en `~/.local/share/betnote/` (independiente del AppImage)
- Compatible con cualquier distribución Linux moderna de 64 bits

## 📦 Estructura del repositorio final

```
betnote/
├── main.py
├── database.py
├── launcher.py
├── requirements.txt
├── run.sh
├── install.sh
├── uninstall.sh
├── build_appimage_complete.sh
├── create_appimage.sh
├── README.md
├── APPIMAGE_README.md
├── BUILD_APPIMAGE.md
├── COMPATIBILITY.md
├── RELEASE_NOTES.md
├── .gitignore
└── appimage_build/
    ├── AppRun
    ├── betnote.desktop
    ├── betnote.svg
    └── usr/
        └── share/
            ├── applications/
            │   └── betnote.desktop
            └── icons/
                └── hicolor/
                    └── 256x256/
                        └── apps/
                            └── betnote.svg
```

**¡Todo listo para publicar!** 🚀
