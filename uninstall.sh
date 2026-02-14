#!/bin/bash

# Desinstalador de BETNOTE

DESKTOP_FILE="betnote.desktop"

echo "🗑️  Desinstalando BETNOTE..."

# Eliminar archivo .desktop
if [ -f ~/.local/share/applications/$DESKTOP_FILE ]; then
    rm ~/.local/share/applications/$DESKTOP_FILE
    echo "✅ Acceso directo eliminado"
fi

echo "✅ BETNOTE desinstalada"
echo ""
echo "💡 Para eliminar completamente la aplicación, borra este directorio"
