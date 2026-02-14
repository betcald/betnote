#!/bin/bash

# Script para crear el AppImage de BETNOTE paso a paso

echo "==================================="
echo "🔨 Creando AppImage de BETNOTE"
echo "==================================="
echo ""

# 1. Descargar appimagetool si no existe
if [ ! -f "appimagetool-x86_64.AppImage" ]; then
    echo "📥 Descargando appimagetool..."
    wget -q --show-progress "https://github.com/AppImage/AppImageKit/releases/download/continuous/appimagetool-x86_64.AppImage"
    chmod +x appimagetool-x86_64.AppImage
    echo "✅ appimagetool descargado"
    echo ""
fi

# 2. Verificar que existe el directorio de construcción
if [ ! -d "appimage_build" ]; then
    echo "❌ Error: No se encuentra el directorio appimage_build"
    echo "   Ejecuta primero: ls -la"
    exit 1
fi

# 3. Asegurar que AppRun es ejecutable
chmod +x appimage_build/AppRun

# 4. Construir el AppImage
echo "📦 Construyendo AppImage..."
echo "   Esto puede tardar unos minutos..."
echo ""

./appimagetool-x86_64.AppImage appimage_build BETNOTE-x86_64.AppImage

# 5. Verificar resultado
if [ -f "BETNOTE-x86_64.AppImage" ]; then
    echo ""
    echo "==================================="
    echo "✅ AppImage creado exitosamente!"
    echo "==================================="
    echo ""
    echo "📁 Archivo: BETNOTE-x86_64.AppImage"
    ls -lh BETNOTE-x86_64.AppImage
    echo ""
    echo "🚀 Para ejecutar:"
    echo "   chmod +x BETNOTE-x86_64.AppImage"
    echo "   ./BETNOTE-x86_64.AppImage"
    echo ""
else
    echo ""
    echo "❌ Error al crear el AppImage"
    exit 1
fi
