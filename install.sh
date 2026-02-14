#!/bin/bash

# Instalador de BETNOTE para Linux
# Crea un acceso directo en el menú de aplicaciones

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_NAME="BETNOTE"
DESKTOP_FILE="betnote.desktop"
ICON_PATH="$SCRIPT_DIR/icon.png"

echo "📝 Instalando BETNOTE..."

# Crear archivo .desktop
mkdir -p ~/.local/share/applications

cat > ~/.local/share/applications/$DESKTOP_FILE << EOF
[Desktop Entry]
Name=BETNOTE
Comment=Aplicación de notas estilo Google Keep
Exec=$SCRIPT_DIR/run.sh
Icon=$ICON_PATH
Type=Application
Terminal=false
Categories=Office;Utility;
Keywords=betnote;notas;google keep;escritorio;
EOF

# Hacer ejecutable
chmod +x ~/.local/share/applications/$DESKTOP_FILE

echo "✅ BETNOTE instalada correctamente"
echo "📍 Puedes encontrarla en tu menú de aplicaciones"
echo ""
echo "Para desinstalar, ejecuta: ./uninstall.sh"
