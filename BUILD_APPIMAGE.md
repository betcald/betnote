# 📦 Instrucciones para crear el AppImage de BETNOTE

## Requisitos previos

- Sistema Linux de 64 bits
- Conexión a Internet (para descargar appimagetool)
- Permisos de ejecución

## Pasos para construir el AppImage

### 1. Preparar el entorno

```bash
# Asegúrate de estar en el directorio del proyecto
cd /ruta/al/proyecto/betnote

# Verificar que todo está limpio (sin datos de prueba)
ls -la
# No debe haber: notes.db, attachments/, test_files/
```

### 2. Ejecutar el script de construcción

```bash
./build_appimage.sh
```

Este script hará lo siguiente:
1. Descargar appimagetool automáticamente
2. Construir el AppImage con todos los archivos necesarios
3. Generar `BETNOTE-x86_64.AppImage`

### 3. Verificar el AppImage creado

```bash
ls -lh BETNOTE-x86_64.AppImage
```

El archivo debe tener entre 50-150 MB aproximadamente.

### 4. Probar el AppImage

```bash
# Hacer ejecutable
chmod +x BETNOTE-x86_64.AppImage

# Ejecutar
./BETNOTE-x86_64.AppImage
```

## 📁 Estructura del AppImage

```
BETNOTE-x86_64.AppImage
├── AppRun (punto de entrada)
├── betnote.desktop (archivo .desktop)
├── betnote.svg (ícono)
├── betnote (enlace a AppRun)
├── main.py (aplicación principal)
├── database.py (módulo de base de datos)
├── requirements.txt (dependencias)
├── launcher.py (lanzador)
└── usr/
    ├── share/
    │   ├── applications/
    │   │   └── betnote.desktop
    │   └── icons/
    │       └── hicolor/256x256/apps/
    │           └── betnote.svg
    └── lib/
```

## 🚀 Distribución

Una vez creado el AppImage:

1. **Subir a GitHub Releases**:
   - Ve a tu repositorio en GitHub
   - Crea un nuevo release
   - Adjunta el archivo `BETNOTE-x86_64.AppImage`
   - Publica el release

2. **Instrucciones para usuarios**:
   ```bash
   # Descargar
   wget https://github.com/tuusuario/betnote/releases/download/v2.0/BETNOTE-x86_64.AppImage
   
   # Hacer ejecutable
   chmod +x BETNOTE-x86_64.AppImage
   
   # Ejecutar
   ./BETNOTE-x86_64.AppImage
   ```

## 📋 Datos de usuario

El AppImage guarda los datos del usuario en:
- `~/.local/share/betnote/notes.db` (base de datos)
- `~/.local/share/betnote/attachments/` (archivos adjuntos)

Esto permite que los datos persistan entre actualizaciones del AppImage.

## 🔧 Solución de problemas

### Error: "appimagetool no encontrado"
El script descargará appimagetool automáticamente. Si falla, descárgalo manualmente:
```bash
wget https://github.com/AppImage/AppImageKit/releases/download/continuous/appimagetool-x86_64.AppImage
chmod +x appimagetool-x86_64.AppImage
```

### Error: "FUSE no disponible"
En sistemas sin FUSE, usa:
```bash
./BETNOTE-x86_64.AppImage --appimage-extract-and-run
```

### El AppImage no inicia
Verifica que las dependencias estén instaladas:
```bash
ldd $(which python3)
```

## 📄 Licencia

El AppImage sigue la misma licencia que el proyecto original.

---

**¡Listo para distribuir!** 🎉
