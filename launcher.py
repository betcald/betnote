#!/usr/bin/env python3
"""
Launcher autónomo para BETNOTE
Este script se encarga de:
1. Crear el entorno virtual si no existe
2. Instalar dependencias automáticamente
3. Ejecutar la aplicación
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

# Configuración
APP_NAME = "BETNOTE"
VENV_DIR = ".venv"
REQUIREMENTS_FILE = "requirements.txt"
MAIN_SCRIPT = "main.py"

def get_python_executable():
    """Obtiene el ejecutable de Python apropiado para el sistema"""
    if platform.system() == "Windows":
        return "python"
    return "python3"

def get_venv_python():
    """Obtiene la ruta al Python del entorno virtual"""
    if platform.system() == "Windows":
        return os.path.join(VENV_DIR, "Scripts", "python.exe")
    return os.path.join(VENV_DIR, "bin", "python")

def get_venv_pip():
    """Obtiene la ruta al pip del entorno virtual"""
    if platform.system() == "Windows":
        return os.path.join(VENV_DIR, "Scripts", "pip.exe")
    return os.path.join(VENV_DIR, "bin", "pip")

def check_venv_exists():
    """Verifica si el entorno virtual existe"""
    return os.path.exists(VENV_DIR) and os.path.isdir(VENV_DIR)

def create_virtual_environment():
    """Crea el entorno virtual"""
    print("🔄 Creando entorno virtual...")
    python_exec = get_python_executable()
    
    try:
        subprocess.run([python_exec, "-m", "venv", VENV_DIR], check=True)
        print("✅ Entorno virtual creado exitosamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al crear entorno virtual: {e}")
        return False
    except FileNotFoundError:
        print(f"❌ No se encontró '{python_exec}'. Asegúrate de tener Python instalado.")
        return False

def install_dependencies():
    """Instala las dependencias en el entorno virtual"""
    print("📦 Instalando dependencias...")
    pip_exec = get_venv_pip()
    
    if not os.path.exists(REQUIREMENTS_FILE):
        print(f"❌ No se encontró {REQUIREMENTS_FILE}")
        return False
    
    try:
        subprocess.run([pip_exec, "install", "--upgrade", "pip"], check=True, capture_output=True)
        subprocess.run([pip_exec, "install", "-r", REQUIREMENTS_FILE], check=True)
        print("✅ Dependencias instaladas exitosamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al instalar dependencias: {e}")
        return False

def run_application():
    """Ejecuta la aplicación principal"""
    print("🚀 Iniciando BETNOTE...")
    python_exec = get_venv_python()
    
    try:
        subprocess.run([python_exec, MAIN_SCRIPT])
    except KeyboardInterrupt:
        print("\n👋 Aplicación cerrada por el usuario")
    except Exception as e:
        print(f"❌ Error al ejecutar la aplicación: {e}")

def setup_application():
    """Configura la aplicación si es necesario"""
    print(f"\n{'='*50}")
    print(f"📝 {APP_NAME} - Configuración Automática")
    print(f"{'='*50}\n")
    
    # Verificar si el entorno virtual existe
    if not check_venv_exists():
        print("ℹ️  No se encontró entorno virtual. Iniciando configuración...\n")
        
        # Crear entorno virtual
        if not create_virtual_environment():
            print("\n❌ No se pudo crear el entorno virtual.")
            print("💡 Asegúrate de tener Python 3 instalado en tu sistema.")
            input("\nPresiona Enter para salir...")
            return False
        
        # Instalar dependencias
        print()
        if not install_dependencies():
            print("\n❌ No se pudieron instalar las dependencias.")
            input("\nPresiona Enter para salir...")
            return False
        
        print("\n✨ ¡Configuración completada!\n")
    else:
        print("✅ Entorno virtual encontrado\n")
    
    return True

def main():
    """Función principal"""
    # Cambiar al directorio del script
    script_dir = Path(__file__).parent.absolute()
    os.chdir(script_dir)
    
    # Configurar la aplicación
    if not setup_application():
        sys.exit(1)
    
    # Ejecutar la aplicación
    run_application()

if __name__ == "__main__":
    main()
