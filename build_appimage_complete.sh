#!/bin/bash

# Script para crear el AppImage de BETNOTE correctamente

echo "==================================="
echo "🔨 Creando AppImage de BETNOTE"
echo "==================================="
echo ""

# Directorio del proyecto
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 1. Verificar que existe el entorno virtual
if [ ! -d ".venv" ]; then
    echo "❌ Error: No se encuentra el entorno virtual .venv"
    echo "   Ejecuta primero: python3 launcher.py"
    exit 1
fi

# 2. Limpiar y preparar directorio de construcción
echo "📁 Preparando directorio de construcción..."
rm -rf appimage_build
mkdir -p appimage_build/usr/lib/python3.14/site-packages
mkdir -p appimage_build/usr/share/applications
mkdir -p appimage_build/usr/share/icons/hicolor/256x256/apps

# 3. Copiar archivos de la aplicación
echo "📋 Copiando archivos de la aplicación..."
cp main.py database.py launcher.py requirements.txt appimage_build/

# 4. Copiar librerías del entorno virtual
echo "📦 Copiando dependencias Python..."
if [ -d ".venv/lib/python3.14/site-packages" ]; then
    cp -r .venv/lib/python3.14/site-packages/* appimage_build/usr/lib/python3.14/site-packages/
elif [ -d ".venv/lib64/python3.14/site-packages" ]; then
    cp -r .venv/lib64/python3.14/site-packages/* appimage_build/usr/lib/python3.14/site-packages/
fi

# 5. Crear archivo .desktop
cat > appimage_build/betnote.desktop << 'EOF'
[Desktop Entry]
Name=BETNOTE
Exec=betnote
Icon=betnote
Type=Application
Categories=Office;
Terminal=false
EOF

cp appimage_build/betnote.desktop appimage_build/usr/share/applications/

# 6. Crear ícono SVG
cat > appimage_build/betnote.svg << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<svg width="256" height="256" viewBox="0 0 256 256" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="256" height="256" rx="40" fill="#fbbc04"/>
  <rect x="20" y="20" width="216" height="216" rx="30" fill="#f9a825"/>
  <rect x="48" y="40" width="160" height="176" rx="12" fill="#ffffff"/>
  <rect x="72" y="80" width="112" height="12" rx="6" fill="#e0e0e0"/>
  <rect x="72" y="110" width="80" height="12" rx="6" fill="#e0e0e0"/>
  <rect x="72" y="140" width="96" height="12" rx="6" fill="#e0e0e0"/>
  <rect x="108" y="20" width="40" height="40" rx="20" fill="#5f6368"/>
</svg>
EOF

cp appimage_build/betnote.svg appimage_build/usr/share/icons/hicolor/256x256/apps/

# 7. Crear AppRun
cat > appimage_build/AppRun << 'EOF'
#!/bin/bash
set -e

APPDIR="$(dirname "$(readlink -f "$0")")"
export APPIMAGE="$(readlink -f "$0")"
export APPDIR="$APPDIR"

# Detectar versión de Python
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '\d+\.\d+' | head -1)
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

# Configurar PYTHONPATH con las librerías incluidas
export PYTHONPATH="$APPDIR/usr/lib/python${PYTHON_MAJOR}.${PYTHON_MINOR}/site-packages:$PYTHONPATH"
export PYTHONPATH="$APPDIR/usr/lib/python3.14/site-packages:$PYTHONPATH"
export PYTHONPATH="$APPDIR/usr/lib/python3.12/site-packages:$PYTHONPATH"
export PYTHONPATH="$APPDIR/usr/lib/python3.11/site-packages:$PYTHONPATH"
export PYTHONPATH="$APPDIR/usr/lib/python3.10/site-packages:$PYTHONPATH"

# Directorio para datos de usuario
USER_DATA_DIR="$HOME/.local/share/betnote"
mkdir -p "$USER_DATA_DIR"
mkdir -p "$USER_DATA_DIR/attachments"

# Ejecutar
exec python3 "$APPDIR/main.py" "$@"
EOF

chmod +x appimage_build/AppRun
ln -sf AppRun appimage_build/betnote

# 8. Descargar appimagetool si no existe
if [ ! -f "appimagetool-x86_64.AppImage" ]; then
    echo "📥 Descargando appimagetool..."
    wget -q --show-progress "https://github.com/AppImage/AppImageKit/releases/download/continuous/appimagetool-x86_64.AppImage"
    chmod +x appimagetool-x86_64.AppImage
fi

# 9. Eliminar AppImage anterior
rm -f BETNOTE-x86_64.AppImage

# 10. Construir AppImage
echo ""
echo "🔨 Construyendo AppImage..."
./appimagetool-x86_64.AppImage appimage_build BETNOTE-x86_64.AppImage

# 11. Verificar
if [ -f "BETNOTE-x86_64.AppImage" ]; then
    echo ""
    echo "==================================="
    echo "✅ AppImage creado exitosamente!"
    echo "==================================="
    ls -lh BETNOTE-x86_64.AppImage
    echo ""
    echo "🚀 Probando..."
    timeout 5 ./BETNOTE-x86_64.AppImage 2>&1 || true
else
    echo "❌ Error al crear el AppImage"
    exit 1
fi
