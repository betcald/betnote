# BETNOTE AppImage

Aplicación de notas estilo Google Keep empaquetada como AppImage.

## 📥 Descarga

Descarga el archivo `BETNOTE-x86_64.AppImage` desde la sección de releases.

## 🚀 Uso

### Hacer ejecutable (primera vez)

```bash
chmod +x BETNOTE-x86_64.AppImage
```

### Ejecutar

```bash
./BETNOTE-x86_64.AppImage
```

### Integración con el sistema

```bash
# Mover a /opt para instalación global
sudo mv BETNOTE-x86_64.AppImage /opt/
sudo chmod +x /opt/BETNOTE-x86_64.AppImage

# Crear acceso directo en el menú
./BETNOTE-x86_64.AppImage --appimage-extract
sudo cp squashfs-root/usr/share/applications/betnote.desktop /usr/share/applications/
```

## 📁 Datos de usuario

BETNOTE guarda tus datos en:
- **Base de datos**: `~/.local/share/betnote/notes.db`
- **Archivos adjuntos**: `~/.local/share/betnote/attachments/`

## ✨ Características

- 🎨 **12 colores** para personalizar notas
- 📎 **Archivos adjuntos** con compresión automática de imágenes
- 🔍 **Búsqueda en tiempo real**
- 📊 **Ordenamiento** por fecha o título
- 🐧 **Compatible** con cualquier distribución Linux moderna

## 🛠️ Requisitos

- Linux de 64 bits
- Python 3.6+ (incluido en el AppImage)
- tkinter (incluido en el AppImage)

## 📋 Límites de archivos

- **Audio/Video**: Máximo 100 MB
- **Imágenes**: Compresión automática a máx. 1920x1080 px
- **Otros**: Sin límite específico

## 📝 Licencia

Este proyecto es de código abierto. Siéntete libre de usarlo y modificarlo.

---

**¡Disfruta tomando notas con BETNOTE!** 🎉
