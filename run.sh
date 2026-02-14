#!/bin/bash

# Script de lanzamiento para BETNOTE en Linux
# Este script hace que la aplicación sea totalmente autónoma

set -e

# Colores para mensajes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Directorio del script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo -e "${BLUE}=======================================${NC}"
echo -e "${BLUE}  📝 BETNOTE - Lanzador Autónomo${NC}"
echo -e "${BLUE}=======================================${NC}"
echo ""

# Verificar si Python 3 está instalado
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Error: Python 3 no está instalado${NC}"
    echo "💡 Instálalo con: sudo apt-get install python3 python3-venv (Debian/Ubuntu)"
    echo "                  sudo dnf install python3 python3-virtualenv (Fedora)"
    exit 1
fi

echo -e "${GREEN}✅ Python 3 encontrado${NC}"

# Ejecutar el launcher de Python
python3 launcher.py
