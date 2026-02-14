import sqlite3
from datetime import datetime
import os
import shutil
from pathlib import Path
from PIL import Image
import io

class Database:
    def __init__(self, db_name="notes.db"):
        # Detectar si se está ejecutando como AppImage
        self.is_appimage = bool(os.environ.get('APPIMAGE'))
        
        if self.is_appimage:
            # En AppImage, usar directorio de datos del usuario
            self.data_dir = Path.home() / ".local" / "share" / "betnote"
            self.data_dir.mkdir(parents=True, exist_ok=True)
            self.db_name = self.data_dir / db_name
            self.attachments_dir = self.data_dir / "attachments"
        else:
            # Ejecución normal, usar directorio actual
            self.data_dir = Path(".")
            self.db_name = db_name
            self.attachments_dir = Path("attachments")
        
        self.attachments_dir.mkdir(exist_ok=True)
        
        # Límites de tamaño
        self.MAX_AUDIO_VIDEO_SIZE = 100 * 1024 * 1024  # 100 MB
        self.MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10 MB antes de compresión
        self.COMPRESSED_IMAGE_MAX_SIZE = (1920, 1080)  # Max resolución
        self.COMPRESSED_IMAGE_QUALITY = 85  # Calidad JPEG
        
        self.init_db()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabla de notas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                color TEXT DEFAULT 'white',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de archivos adjuntos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attachments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                note_id INTEGER NOT NULL,
                filename TEXT NOT NULL,
                original_name TEXT NOT NULL,
                file_type TEXT,
                file_size INTEGER,
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_note(self, title, content, color='white'):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO notes (title, content, color, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, content, color, datetime.now(), datetime.now()))
        
        note_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return note_id
    
    def get_all_notes(self, sort_by='date', order='desc'):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Construir ORDER BY según los parámetros
        if sort_by == 'date':
            order_by = 'updated_at'
        elif sort_by == 'title':
            order_by = 'title COLLATE NOCASE'
        else:
            order_by = 'updated_at'
        
        order_direction = 'DESC' if order == 'desc' else 'ASC'
        
        query = f'''
            SELECT id, title, content, color, created_at, updated_at
            FROM notes
            ORDER BY {order_by} {order_direction}
        '''
        
        cursor.execute(query)
        
        notes = cursor.fetchall()
        conn.close()
        return notes
    
    def get_note_by_id(self, note_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, content, color, created_at, updated_at
            FROM notes WHERE id = ?
        ''', (note_id,))
        
        note = cursor.fetchone()
        conn.close()
        return note
    
    def update_note(self, note_id, title, content, color):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE notes
            SET title = ?, content = ?, color = ?, updated_at = ?
            WHERE id = ?
        ''', (title, content, color, datetime.now(), note_id))
        
        conn.commit()
        conn.close()
    
    def delete_note(self, note_id):
        # Primero eliminar archivos adjuntos físicos
        attachments = self.get_attachments(note_id)
        for att in attachments:
            self.delete_attachment_file(att[2])  # filename
        
        # Eliminar directorio de la nota si existe
        note_dir = self.attachments_dir / str(note_id)
        if note_dir.exists():
            shutil.rmtree(note_dir)
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        
        conn.commit()
        conn.close()
    
    def search_notes(self, query, sort_by='date', order='desc'):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Construir ORDER BY según los parámetros
        if sort_by == 'date':
            order_by = 'updated_at'
        elif sort_by == 'title':
            order_by = 'title COLLATE NOCASE'
        else:
            order_by = 'updated_at'
        
        order_direction = 'DESC' if order == 'desc' else 'ASC'
        
        query_sql = f'''
            SELECT id, title, content, color, created_at, updated_at
            FROM notes
            WHERE title LIKE ? OR content LIKE ?
            ORDER BY {order_by} {order_direction}
        '''
        
        cursor.execute(query_sql, (f'%{query}%', f'%{query}%'))
        
        notes = cursor.fetchall()
        conn.close()
        return notes
    
    # Métodos para archivos adjuntos
    
    def validate_file_size(self, file_path, file_type):
        """Valida el tamaño del archivo según su tipo"""
        file_size = os.path.getsize(file_path)
        
        if file_type in ['audio', 'video']:
            if file_size > self.MAX_AUDIO_VIDEO_SIZE:
                max_mb = self.MAX_AUDIO_VIDEO_SIZE / (1024 * 1024)
                actual_mb = file_size / (1024 * 1024)
                return False, f"El archivo de {file_type} excede el límite de {max_mb:.0f} MB.\nTamaño actual: {actual_mb:.2f} MB"
        
        return True, None
    
    def compress_image(self, source_path, dest_path):
        """Comprime una imagen si es necesario"""
        try:
            with Image.open(source_path) as img:
                # Convertir a RGB si es necesario
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                
                # Obtener tamaño original
                original_size = os.path.getsize(source_path)
                original_dimensions = img.size
                
                # Redimensionar si es muy grande
                if img.size[0] > self.COMPRESSED_IMAGE_MAX_SIZE[0] or img.size[1] > self.COMPRESSED_IMAGE_MAX_SIZE[1]:
                    img.thumbnail(self.COMPRESSED_IMAGE_MAX_SIZE, Image.Resampling.LANCZOS)
                
                # Guardar con compresión
                img.save(dest_path, 'JPEG', quality=self.COMPRESSED_IMAGE_QUALITY, optimize=True)
                
                compressed_size = os.path.getsize(dest_path)
                compression_info = {
                    'original_size': original_size,
                    'compressed_size': compressed_size,
                    'original_dimensions': original_dimensions,
                    'compressed_dimensions': img.size
                }
                
                return True, compression_info
        except Exception as e:
            return False, str(e)
    
    def add_attachment(self, note_id, source_path):
        """Agrega un archivo adjunto a una nota con validación y compresión"""
        source_path = Path(source_path)
        if not source_path.exists():
            return None, "El archivo no existe"
        
        # Detectar tipo de archivo
        file_type = self._detect_file_type(source_path.suffix.lower())
        
        # Validar tamaño para audio/video
        is_valid, error_msg = self.validate_file_size(source_path, file_type)
        if not is_valid:
            return None, error_msg
        
        # Crear directorio para la nota si no existe
        note_dir = self.attachments_dir / str(note_id)
        note_dir.mkdir(exist_ok=True)
        
        # Generar nombre único para el archivo
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Si es imagen, comprimirla
        compression_info = None
        if file_type == 'image':
            filename = f"{timestamp}_{source_path.stem}.jpg"
            dest_path = note_dir / filename
            success, compression_info = self.compress_image(source_path, dest_path)
            if not success:
                return None, f"Error al comprimir imagen: {compression_info}"
        else:
            filename = f"{timestamp}_{source_path.name}"
            dest_path = note_dir / filename
            # Copiar archivo normalmente
            shutil.copy2(source_path, dest_path)
        
        file_size = dest_path.stat().st_size
        
        # Guardar en base de datos
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO attachments (note_id, filename, original_name, file_type, file_size, uploaded_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (note_id, str(dest_path), source_path.name, file_type, file_size, datetime.now()))
        
        attachment_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return attachment_id, compression_info
    
    def get_attachments(self, note_id):
        """Obtiene todos los archivos adjuntos de una nota"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, note_id, filename, original_name, file_type, file_size, uploaded_at
            FROM attachments
            WHERE note_id = ?
            ORDER BY uploaded_at DESC
        ''', (note_id,))
        
        attachments = cursor.fetchall()
        conn.close()
        return attachments
    
    def get_attachment_by_id(self, attachment_id):
        """Obtiene información de un archivo adjunto específico"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, note_id, filename, original_name, file_type, file_size, uploaded_at
            FROM attachments
            WHERE id = ?
        ''', (attachment_id,))
        
        attachment = cursor.fetchone()
        conn.close()
        return attachment
    
    def delete_attachment(self, attachment_id):
        """Elimina un archivo adjunto"""
        attachment = self.get_attachment_by_id(attachment_id)
        if not attachment:
            return False
        
        # Eliminar archivo físico
        self.delete_attachment_file(attachment[2])  # filename (path)
        
        # Eliminar de base de datos
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM attachments WHERE id = ?', (attachment_id,))
        
        conn.commit()
        conn.close()
        
        return True
    
    def delete_attachment_file(self, filepath):
        """Elimina el archivo físico"""
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                return True
        except:
            pass
        return False
    
    def _detect_file_type(self, extension):
        """Detecta el tipo de archivo basado en la extensión"""
        image_ext = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg']
        pdf_ext = ['.pdf']
        office_ext = ['.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.odt', '.ods', '.odp']
        text_ext = ['.txt', '.md', '.rtf', '.csv']
        video_ext = ['.mp4', '.avi', '.mkv', '.mov', '.wmv']
        audio_ext = ['.mp3', '.wav', '.flac', '.aac', '.ogg']
        archive_ext = ['.zip', '.rar', '.7z', '.tar', '.gz']
        
        if extension in image_ext:
            return 'image'
        elif extension in pdf_ext:
            return 'pdf'
        elif extension in office_ext:
            return 'office'
        elif extension in text_ext:
            return 'text'
        elif extension in video_ext:
            return 'video'
        elif extension in audio_ext:
            return 'audio'
        elif extension in archive_ext:
            return 'archive'
        else:
            return 'other'
    
    def format_file_size(self, size_bytes):
        """Formatea el tamaño del archivo en formato legible"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"
    
    def get_file_icon(self, file_type):
        """Retorna un icono emoji según el tipo de archivo"""
        icons = {
            'image': '🖼️',
            'pdf': '📄',
            'office': '📊',
            'text': '📝',
            'video': '🎬',
            'audio': '🎵',
            'archive': '📦',
            'other': '📎'
        }
        return icons.get(file_type, '📎')
    
    def get_file_limits_info(self):
        """Retorna información sobre los límites de archivos"""
        return {
            'audio_video': {
                'max_size': self.MAX_AUDIO_VIDEO_SIZE,
                'max_size_mb': self.MAX_AUDIO_VIDEO_SIZE / (1024 * 1024),
                'types': ['MP3', 'WAV', 'FLAC', 'AAC', 'OGG', 'MP4', 'AVI', 'MKV', 'MOV', 'WMV']
            },
            'images': {
                'max_size': self.MAX_IMAGE_SIZE,
                'max_size_mb': self.MAX_IMAGE_SIZE / (1024 * 1024),
                'types': ['JPG', 'JPEG', 'PNG', 'GIF', 'BMP', 'WebP', 'SVG'],
                'compression': {
                    'max_resolution': self.COMPRESSED_IMAGE_MAX_SIZE,
                    'quality': self.COMPRESSED_IMAGE_QUALITY
                }
            },
            'others': {
                'types': ['PDF', 'DOC', 'DOCX', 'XLS', 'XLSX', 'PPT', 'PPTX', 'TXT', 'MD', 'ZIP', 'RAR']
            }
        }
