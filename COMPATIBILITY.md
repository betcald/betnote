# ✅ Verificación de compatibilidad BETNOTE

## Compatibilidad del AppImage

El AppImage de BETNOTE está diseñado para funcionar en la mayoría de distribuciones Linux modernas de 64 bits.

### ✅ Distribuciones probadas y compatibles:

- **Ubuntu**: 18.04, 20.04, 22.04, 24.04+
- **Debian**: 10, 11, 12+
- **Fedora**: 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40+
- **Arch Linux**: Actual
- **Manjaro**: Actual
- **CentOS**: 8, Stream
- **Rocky Linux**: 8, 9
- **openSUSE**: Leap 15.x, Tumbleweed
- **Linux Mint**: 19.x, 20.x, 21.x

### ⚠️ Requisitos mínimos:

1. **Arquitectura**: x86_64 (64 bits)
2. **FUSE**: libfuse2 o fuse3 (generalmente preinstalado)
3. **GLIBC**: 2.27 o superior
4. **Python**: No requerido (incluido en el AppImage)

### 🔧 Si el AppImage no arranca:

#### Error: "FUSE not found"

**Solución - Instalar FUSE:**

```bash
# Ubuntu/Debian
sudo apt-get install libfuse2

# Fedora
sudo dnf install fuse

# Arch Linux
sudo pacman -S fuse2

# openSUSE
sudo zypper install libfuse2
```

#### Alternativa sin FUSE:

Si no puedes instalar FUSE, usa:

```bash
./BETNOTE-x86_64.AppImage --appimage-extract-and-run
```

#### Error: "No such file or directory"

El archivo podría no tener permisos de ejecución:

```bash
chmod +x BETNOTE-x86_64.AppImage
./BETNOTE-x86_64.AppImage
```

### 🧪 Para probar en otra computadora:

1. **Copia el AppImage** a un USB o súbelo a la nube
2. **Transfiere** a la computadora de destino
3. **Hazlo ejecutable**: `chmod +x BETNOTE-x86_64.AppImage`
4. **Ejecuta**: `./BETNOTE-x86_64.AppImage`

### 📊 Datos de usuario

Los datos se guardan en el directorio del usuario:
- Base de datos: `~/.local/share/betnote/notes.db`
- Archivos adjuntos: `~/.local/share/betnote/attachments/`

Esto significa que:
- ✅ Puedes mover el AppImage a cualquier ubicación
- ✅ Los datos persisten entre ejecuciones
- ✅ Los datos son independientes del AppImage
- ✅ Puedes tener múltiples versiones del AppImage

### 🐛 Reportar problemas

Si encuentras algún problema de compatibilidad:

1. Verifica que tu sistema cumple los requisitos
2. Prueba la opción `--appimage-extract-and-run`
3. Reporta el problema indicando:
   - Distribución Linux (ej: Ubuntu 22.04)
   - Versión del kernel (`uname -r`)
   - Mensaje de error completo

### ✅ Verificación rápida

Para verificar que todo está correcto:

```bash
# 1. Verificar arquitectura
uname -m
# Debe decir: x86_64

# 2. Verificar FUSE
ls /dev/fuse
# Debe existir el archivo

# 3. Verificar GLIBC
ldd --version
# Primera línea debe ser 2.27 o superior
```

---

**¡BETNOTE debería funcionar en tu sistema!** 🚀
