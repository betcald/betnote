import tkinter as tk
from tkinter import ttk, messagebox, filedialog, BOTH, LEFT, RIGHT, X, W, Y, WORD, END, NSEW, NW, VERTICAL, BOTTOM, TOP
import ttkbootstrap as ttkb
from database import Database
from datetime import datetime
from pathlib import Path
import os

# Configurar directorio de trabajo para AppImage
if os.environ.get('APPIMAGE'):
    # En AppImage, cambiar al directorio de datos del usuario
    appimage_data_dir = Path.home() / ".local" / "share" / "betnote"
    appimage_data_dir.mkdir(parents=True, exist_ok=True)
    os.chdir(appimage_data_dir)

class NoteCard(tk.Frame):
    COLORS = {
        'white': '#ffffff',
        'red': '#f28b82',
        'orange': '#fbbc04',
        'yellow': '#fff475',
        'green': '#ccff90',
        'teal': '#a7ffeb',
        'blue': '#cbf0f8',
        'darkblue': '#aecbfa',
        'purple': '#d7aefb',
        'pink': '#fdcfe8',
        'brown': '#e6c9a8',
        'gray': '#e8eaed'
    }
    
    def __init__(self, parent, note_data, attachments, on_edit, on_delete, **kwargs):
        super().__init__(parent, **kwargs)
        self.note_data = note_data
        self.attachments = attachments
        self.on_edit = on_edit
        self.on_delete = on_delete
        self.note_id = note_data[0]
        self.title = note_data[1]
        self.content = note_data[2]
        self.color = note_data[3]
        self.created_at = note_data[4]
        self.updated_at = note_data[5]
        
        # Aplicar color de fondo
        bg_color = self.COLORS.get(self.color, '#ffffff')
        self.configure(bg=bg_color, padx=2, pady=2)
        
        # Frame interno con borde
        self.inner_frame = tk.Frame(self, bg=bg_color, padx=10, pady=10)
        self.inner_frame.pack(fill=BOTH, expand=True)
        
        # Título
        self.title_label = tk.Label(
            self.inner_frame, 
            text=self.title, 
            font=('Helvetica', 12, 'bold'),
            wraplength=220,
            bg=bg_color,
            fg='#202124',
            justify=LEFT
        )
        self.title_label.pack(anchor=W, pady=(0, 5))
        
        # Contenido
        self.content_label = tk.Label(
            self.inner_frame, 
            text=self.content, 
            font=('Helvetica', 10),
            wraplength=220,
            justify=LEFT,
            bg=bg_color,
            fg='#5f6368'
        )
        self.content_label.pack(anchor=W, pady=(0, 10), fill=X)
        
        # Archivos adjuntos (si hay)
        if self.attachments:
            self.show_attachments(bg_color)
        
        # Fecha
        self.date_label = tk.Label(
            self.inner_frame,
            text=self.format_date(self.updated_at),
            font=('Helvetica', 8),
            bg=bg_color,
            fg='#80868b'
        )
        self.date_label.pack(anchor=W, pady=(0, 5))
        
        # Frame para botones
        self.buttons_frame = tk.Frame(self.inner_frame, bg=bg_color)
        self.buttons_frame.pack(fill=X, pady=(5, 0))
        
        # Botón editar
        self.edit_btn = ttkb.Button(
            self.buttons_frame,
            text='✏️',
            command=self.edit_note,
            bootstyle='info-outline',
            width=3
        )
        self.edit_btn.pack(side=LEFT, padx=2)
        
        # Botón eliminar
        self.delete_btn = ttkb.Button(
            self.buttons_frame,
            text='🗑️',
            command=self.delete_note,
            bootstyle='danger-outline',
            width=3
        )
        self.delete_btn.pack(side=RIGHT, padx=2)
        
        # Efecto hover
        self.bind('<Enter>', self.on_enter)
        self.bind('<Leave>', self.on_leave)
        self.configure(cursor='hand2')
        
    def show_attachments(self, bg_color):
        """Muestra los archivos adjuntos en la tarjeta"""
        attachments_frame = tk.Frame(self.inner_frame, bg=bg_color)
        attachments_frame.pack(fill=X, pady=(0, 10))
        
        # Mostrar hasta 3 archivos
        for i, att in enumerate(self.attachments[:3]):
            file_type = att[4]
            icon = self.get_file_icon(file_type)
            original_name = att[3]
            
            # Truncar nombre si es muy largo
            if len(original_name) > 20:
                display_name = original_name[:17] + '...'
            else:
                display_name = original_name
            
            file_label = tk.Label(
                attachments_frame,
                text=f'{icon} {display_name}',
                font=('Helvetica', 9),
                bg=bg_color,
                fg='#5f6368',
                anchor=W
            )
            file_label.pack(fill=X, pady=1)
        
        # Si hay más archivos, mostrar contador
        if len(self.attachments) > 3:
            more_label = tk.Label(
                attachments_frame,
                text=f'+{len(self.attachments) - 3} más',
                font=('Helvetica', 8),
                bg=bg_color,
                fg='#80868b',
                anchor=W
            )
            more_label.pack(fill=X, pady=1)
    
    def get_file_icon(self, file_type):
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
        
    def on_enter(self, event):
        self.configure(highlightbackground='#dadce0', highlightthickness=2)
        
    def on_leave(self, event):
        self.configure(highlightthickness=0)
        
    def format_date(self, date_str):
        try:
            dt = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S.%f')
            return dt.strftime('%d/%m/%Y %H:%M')
        except:
            try:
                dt = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
                return dt.strftime('%d/%m/%Y %H:%M')
            except:
                return date_str
    
    def edit_note(self):
        self.on_edit(self.note_id)
        
    def delete_note(self):
        self.on_delete(self.note_id)

class AttachmentWidget(tk.Frame):
    """Widget para mostrar un archivo adjunto en el editor"""
    def __init__(self, parent, attachment_data, on_delete, **kwargs):
        super().__init__(parent, **kwargs)
        self.attachment_data = attachment_data
        self.on_delete = on_delete
        self.att_id = attachment_data[0]
        self.filename = attachment_data[2]
        self.original_name = attachment_data[3]
        self.file_type = attachment_data[4]
        self.file_size = attachment_data[5]
        
        self.configure(bg='#f8f9fa', padx=10, pady=5, relief=tk.RIDGE, bd=1)
        
        # Icono según tipo
        icon = self.get_file_icon()
        
        # Info del archivo
        info_frame = tk.Frame(self, bg='#f8f9fa')
        info_frame.pack(side=LEFT, fill=X, expand=True)
        
        name_label = tk.Label(
            info_frame,
            text=f'{icon} {self.original_name}',
            font=('Helvetica', 10),
            bg='#f8f9fa',
            anchor=W
        )
        name_label.pack(fill=X)
        
        size_label = tk.Label(
            info_frame,
            text=self.format_size(self.file_size),
            font=('Helvetica', 8),
            bg='#f8f9fa',
            fg='#80868b',
            anchor=W
        )
        size_label.pack(fill=X)
        
        # Botón eliminar
        delete_btn = ttkb.Button(
            self,
            text='🗑️',
            command=self.delete_attachment,
            bootstyle='danger-outline',
            width=3
        )
        delete_btn.pack(side=RIGHT, padx=5)
        
        # Botón descargar
        download_btn = ttkb.Button(
            self,
            text='💾',
            command=self.download_attachment,
            bootstyle='info-outline',
            width=3
        )
        download_btn.pack(side=RIGHT, padx=5)
    
    def get_file_icon(self):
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
        return icons.get(self.file_type, '📎')
    
    def format_size(self, size_bytes):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"
    
    def delete_attachment(self):
        if messagebox.askyesno('Confirmar', f'¿Eliminar {self.original_name}?'):
            self.on_delete(self.att_id)
    
    def download_attachment(self):
        dest_path = filedialog.asksaveasfilename(
            defaultextension='',
            initialfile=self.original_name
        )
        if dest_path:
            try:
                import shutil
                shutil.copy2(self.filename, dest_path)
                messagebox.showinfo('Éxito', f'Archivo guardado en:\n{dest_path}')
            except Exception as e:
                messagebox.showerror('Error', f'No se pudo guardar el archivo:\n{str(e)}')

class NoteEditor(ttkb.Toplevel):
    COLORS = {
        '⚪ Blanco': 'white',
        '🔴 Rojo': 'red',
        '🟠 Naranja': 'orange',
        '🟡 Amarillo': 'yellow',
        '🟢 Verde': 'green',
        '🔵 Turquesa': 'teal',
        '💙 Azul claro': 'blue',
        '💙 Azul oscuro': 'darkblue',
        '💜 Morado': 'purple',
        '💗 Rosa': 'pink',
        '🟤 Marrón': 'brown',
        '⚫ Gris': 'gray'
    }
    
    def __init__(self, parent, db, note_id=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.db = db
        self.note_id = note_id
        self.selected_color = 'white'
        self.attachments = []
        
        self.title('Nueva Nota' if note_id is None else 'Editar Nota')
        self.geometry('600x700')
        self.resizable(False, False)
        
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
        
        if note_id:
            self.load_note()
            self.load_attachments()
            
        self.center_window()
        
    def center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_widgets(self):
        main_frame = ttkb.Frame(self, padding=20)
        main_frame.pack(fill=BOTH, expand=True)
        
        title_label = ttkb.Label(main_frame, text='Título', font=('Helvetica', 11, 'bold'))
        title_label.pack(anchor=W, pady=(0, 5))
        
        self.title_entry = ttkb.Entry(main_frame, font=('Helvetica', 11))
        self.title_entry.pack(fill=X, pady=(0, 15))
        
        content_label = ttkb.Label(main_frame, text='Contenido', font=('Helvetica', 11, 'bold'))
        content_label.pack(anchor=W, pady=(0, 5))
        
        self.content_text = tk.Text(main_frame, font=('Helvetica', 11), height=10, wrap=WORD)
        self.content_text.pack(fill=X, pady=(0, 15))
        
        # Sección de archivos adjuntos
        attachments_label = ttkb.Label(main_frame, text='Archivos Adjuntos', font=('Helvetica', 11, 'bold'))
        attachments_label.pack(anchor=W, pady=(0, 5))
        
        # Frame para lista de adjuntos con scroll
        self.attachments_container = tk.Frame(main_frame)
        self.attachments_container.pack(fill=X, pady=(0, 10))
        
        # Botón para adjuntar archivos
        self.attach_btn = ttkb.Button(
            main_frame,
            text='📎 Adjuntar Archivo',
            command=self.attach_file,
            bootstyle='info',
            width=20
        )
        self.attach_btn.pack(anchor=W, pady=(0, 15))
        
        color_label = ttkb.Label(main_frame, text='Color', font=('Helvetica', 11, 'bold'))
        color_label.pack(anchor=W, pady=(0, 5))
        
        self.color_var = tk.StringVar(value='⚪ Blanco')
        self.color_combo = ttkb.Combobox(
            main_frame,
            textvariable=self.color_var,
            values=list(self.COLORS.keys()),
            state='readonly',
            font=('Helvetica', 10)
        )
        self.color_combo.pack(fill=X, pady=(0, 20))
        self.color_combo.bind('<<ComboboxSelected>>', self.on_color_change)
        
        buttons_frame = ttkb.Frame(main_frame)
        buttons_frame.pack(fill=X)
        
        cancel_btn = ttkb.Button(
            buttons_frame,
            text='Cancelar',
            command=self.destroy,
            bootstyle='secondary',
            width=12
        )
        cancel_btn.pack(side=LEFT, padx=5)
        
        save_btn = ttkb.Button(
            buttons_frame,
            text='Guardar',
            command=self.save_note,
            bootstyle='success',
            width=12
        )
        save_btn.pack(side=RIGHT, padx=5)
        
    def attach_file(self):
        """Abre diálogo para seleccionar y adjuntar archivo con validaciones"""
        file_path = filedialog.askopenfilename(
            title='Seleccionar archivo',
            filetypes=[
                ('Todos los archivos', '*.*'),
                ('Imágenes', '*.png *.jpg *.jpeg *.gif *.bmp'),
                ('Documentos PDF', '*.pdf'),
                ('Documentos Office', '*.doc *.docx *.xls *.xlsx *.ppt *.pptx'),
                ('Documentos de texto', '*.txt *.md *.csv'),
                ('Archivos de audio', '*.mp3 *.wav *.flac'),
                ('Archivos de video', '*.mp4 *.avi *.mkv'),
            ]
        )
        
        if file_path:
            # Si es nota nueva, primero crearla
            if not self.note_id:
                title = self.title_entry.get().strip()
                content = self.content_text.get('1.0', END).strip()
                
                if not title:
                    messagebox.showwarning('Advertencia', 'Primero ingresa un título para la nota', parent=self)
                    return
                    
                self.note_id = self.db.create_note(title, content, self.selected_color)
            
            # Agregar archivo con validación
            attachment_id, result = self.db.add_attachment(self.note_id, file_path)
            
            if attachment_id:
                self.load_attachments()
                
                # Mostrar mensaje según el tipo de resultado
                if isinstance(result, dict):
                    # Es una imagen comprimida
                    orig_size = self.db.format_file_size(result['original_size'])
                    comp_size = self.db.format_file_size(result['compressed_size'])
                    message = f"✅ Imagen adjuntada y comprimida\n\n"
                    message += f"Tamaño original: {orig_size}\n"
                    message += f"Tamaño comprimido: {comp_size}\n"
                    message += f"Resolución: {result['compressed_dimensions'][0]}x{result['compressed_dimensions'][1]}"
                    messagebox.showinfo('Éxito', message, parent=self)
                else:
                    messagebox.showinfo('Éxito', 'Archivo adjuntado correctamente', parent=self)
            else:
                # Error - result contiene el mensaje de error
                messagebox.showerror('Error', f'No se pudo adjuntar el archivo:\n\n{result}', parent=self)
    
    def load_attachments(self):
        """Carga y muestra los archivos adjuntos"""
        # Limpiar contenedor
        for widget in self.attachments_container.winfo_children():
            widget.destroy()
        
        if not self.note_id:
            return
        
        self.attachments = self.db.get_attachments(self.note_id)
        
        if self.attachments:
            for att in self.attachments:
                widget = AttachmentWidget(
                    self.attachments_container,
                    att,
                    on_delete=self.delete_attachment,
                    pady=2
                )
                widget.pack(fill=X, pady=2)
    
    def delete_attachment(self, attachment_id):
        """Elimina un archivo adjunto"""
        if self.db.delete_attachment(attachment_id):
            self.load_attachments()
        
    def on_color_change(self, event=None):
        color_name = self.color_var.get()
        self.selected_color = self.COLORS.get(color_name, 'white')
        
    def load_note(self):
        note = self.db.get_note_by_id(self.note_id)
        if note:
            self.title_entry.insert(0, note[1])
            self.content_text.insert('1.0', note[2])
            self.selected_color = note[3]
            
            for name, color_code in self.COLORS.items():
                if color_code == self.selected_color:
                    self.color_var.set(name)
                    break
                    
    def save_note(self):
        title = self.title_entry.get().strip()
        content = self.content_text.get('1.0', END).strip()
        
        if not title:
            messagebox.showwarning('Advertencia', 'El título es obligatorio', parent=self)
            return
            
        if not content:
            messagebox.showwarning('Advertencia', 'El contenido es obligatorio', parent=self)
            return
            
        try:
            if self.note_id:
                self.db.update_note(self.note_id, title, content, self.selected_color)
            else:
                self.note_id = self.db.create_note(title, content, self.selected_color)
                
            self.destroy()
        except Exception as e:
            messagebox.showerror('Error', f'Error al guardar la nota: {str(e)}', parent=self)

class AboutDialog(ttkb.Toplevel):
    """Ventana Acerca de"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.title('Acerca de BETNOTE')
        self.geometry('450x400')
        self.resizable(False, False)
        
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
        self.center_window()
        
    def center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_widgets(self):
        main_frame = ttkb.Frame(self, padding=30)
        main_frame.pack(fill=BOTH, expand=True)
        
        # Icono/Logo
        logo_label = ttkb.Label(
            main_frame,
            text='📝',
            font=('Helvetica', 64)
        )
        logo_label.pack(pady=(0, 10))
        
        # Título
        title_label = ttkb.Label(
            main_frame,
            text='BETNOTE',
            font=('Helvetica', 20, 'bold')
        )
        title_label.pack()
        
        # Subtítulo
        subtitle_label = ttkb.Label(
            main_frame,
            text='Una aplicación de notas estilo Google Keep',
            font=('Helvetica', 11),
            bootstyle='secondary'
        )
        subtitle_label.pack(pady=(5, 20))
        
        # Versión
        version_label = ttkb.Label(
            main_frame,
            text='Versión 2.0',
            font=('Helvetica', 10)
        )
        version_label.pack()
        
        # Descripción
        desc_text = """BETNOTE te permite crear, editar y organizar notas
de manera sencilla e intuitiva.

Características principales:
• 12 colores para personalizar notas
• Archivos adjuntos con compresión automática
• Búsqueda y ordenamiento avanzado
• Interfaz moderna y responsive"""
        
        desc_label = tk.Label(
            main_frame,
            text=desc_text,
            font=('Helvetica', 10),
            justify=LEFT,
            wraplength=380
        )
        desc_label.pack(pady=20)
        
        # Autor
        author_label = ttkb.Label(
            main_frame,
            text='Desarrollado con ❤️ usando Python y Tkinter',
            font=('Helvetica', 9),
            bootstyle='secondary'
        )
        author_label.pack(pady=(10, 0))
        
        # Botón cerrar
        close_btn = ttkb.Button(
            main_frame,
            text='Cerrar',
            command=self.destroy,
            bootstyle='primary',
            width=15
        )
        close_btn.pack(pady=20)

class InfoDialog(ttkb.Toplevel):
    """Ventana de información de uso y límites"""
    def __init__(self, parent, db, **kwargs):
        super().__init__(parent, **kwargs)
        self.title('Información de Uso y Límites')
        self.geometry('550x600')
        self.resizable(False, False)
        self.db = db
        
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
        self.center_window()
        
    def center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_widgets(self):
        main_frame = ttkb.Frame(self, padding=20)
        main_frame.pack(fill=BOTH, expand=True)
        
        # Título
        title_label = ttkb.Label(
            main_frame,
            text='📋 Información de Uso y Límites',
            font=('Helvetica', 16, 'bold')
        )
        title_label.pack(anchor=W, pady=(0, 20))
        
        # Crear canvas con scrollbar para contenido
        canvas_frame = ttkb.Frame(main_frame)
        canvas_frame.pack(fill=BOTH, expand=True)
        
        canvas = tk.Canvas(canvas_frame, highlightthickness=0)
        scrollbar = ttkb.Scrollbar(canvas_frame, orient=VERTICAL, command=canvas.yview)
        
        content_frame = ttkb.Frame(canvas)
        
        canvas.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=RIGHT, fill=Y)
        canvas.pack(side=LEFT, fill=BOTH, expand=True)
        canvas.create_window((0, 0), window=content_frame, anchor=NW, width=480)
        
        # Sección 1: Audio y Video
        audio_video_frame = self.create_section_frame(content_frame, '🎵 Audio y Video', '#ffebee')
        
        tk.Label(
            audio_video_frame,
            text='Límite máximo: 100 MB',
            font=('Helvetica', 11, 'bold'),
            bg='#ffebee',
            fg='#c62828'
        ).pack(anchor=W, pady=(0, 10))
        
        tk.Label(
            audio_video_frame,
            text='Formatos soportados:',
            font=('Helvetica', 10, 'bold'),
            bg='#ffebee'
        ).pack(anchor=W)
        
        formats_text = "Audio: MP3, WAV, FLAC, AAC, OGG\nVideo: MP4, AVI, MKV, MOV, WMV"
        tk.Label(
            audio_video_frame,
            text=formats_text,
            font=('Helvetica', 9),
            bg='#ffebee',
            justify=LEFT
        ).pack(anchor=W, pady=(5, 0))
        
        # Sección 2: Imágenes
        image_frame = self.create_section_frame(content_frame, '🖼️ Imágenes', '#e8f5e9')
        
        tk.Label(
            image_frame,
            text='Compresión automática activada',
            font=('Helvetica', 11, 'bold'),
            bg='#e8f5e9',
            fg='#2e7d32'
        ).pack(anchor=W, pady=(0, 10))
        
        tk.Label(
            image_frame,
            text='• Máxima resolución: 1920x1080 px\n• Calidad JPEG: 85%\n• Formato de salida: JPG',
            font=('Helvetica', 9),
            bg='#e8f5e9',
            justify=LEFT
        ).pack(anchor=W)
        
        tk.Label(
            image_frame,
            text='\nFormatos de entrada soportados:',
            font=('Helvetica', 10, 'bold'),
            bg='#e8f5e9'
        ).pack(anchor=W)
        
        tk.Label(
            image_frame,
            text='JPG, JPEG, PNG, GIF, BMP, WebP, SVG',
            font=('Helvetica', 9),
            bg='#e8f5e9'
        ).pack(anchor=W)
        
        # Sección 3: Otros documentos
        docs_frame = self.create_section_frame(content_frame, '📄 Otros Documentos', '#e3f2fd')
        
        tk.Label(
            docs_frame,
            text='Sin límite de tamaño específico',
            font=('Helvetica', 11, 'bold'),
            bg='#e3f2fd',
            fg='#1565c0'
        ).pack(anchor=W, pady=(0, 10))
        
        tk.Label(
            docs_frame,
            text='Tipos soportados:',
            font=('Helvetica', 10, 'bold'),
            bg='#e3f2fd'
        ).pack(anchor=W)
        
        docs_text = """• PDF - Documentos PDF
• Office: DOC, DOCX, XLS, XLSX, PPT, PPTX
• OpenDocument: ODT, ODS, ODP
• Texto: TXT, MD, RTF, CSV
• Archivos comprimidos: ZIP, RAR, 7Z"""
        
        tk.Label(
            docs_frame,
            text=docs_text,
            font=('Helvetica', 9),
            bg='#e3f2fd',
            justify=LEFT
        ).pack(anchor=W, pady=(5, 0))
        
        # Sección 4: Uso general
        usage_frame = self.create_section_frame(content_frame, '💡 Consejos de Uso', '#fff9c4')
        
        tips_text = """• Las notas se guardan automáticamente
• Puedes adjuntar varios archivos por nota
• Los archivos se almacenan localmente
• Usa colores para organizar tus notas
• La búsqueda funciona en títulos y contenido
• Puedes ordenar por fecha o título"""
        
        tk.Label(
            usage_frame,
            text=tips_text,
            font=('Helvetica', 9),
            bg='#fff9c4',
            justify=LEFT
        ).pack(anchor=W)
        
        # Actualizar scrollregion
        content_frame.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox('all'))
        
        # Botón cerrar
        close_btn = ttkb.Button(
            main_frame,
            text='Cerrar',
            command=self.destroy,
            bootstyle='primary',
            width=15
        )
        close_btn.pack(pady=(20, 0))
        
    def create_section_frame(self, parent, title, bg_color):
        """Crea un frame de sección con título"""
        section = tk.Frame(parent, bg=bg_color, padx=15, pady=15, relief=tk.RIDGE, bd=1)
        section.pack(fill=X, pady=10, padx=5)
        
        tk.Label(
            section,
            text=title,
            font=('Helvetica', 12, 'bold'),
            bg=bg_color
        ).pack(anchor=W, pady=(0, 10))
        
        return section

class BetnoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title('BETNOTE - Google Keep Style')
        self.root.geometry('1200x800')
        self.root.minsize(800, 600)
        
        self.db = Database()
        
        self.style = ttkb.Style(theme='flatly')
        
        # Variables de ordenamiento
        self.sort_by = tk.StringVar(value='date')
        self.sort_order = tk.StringVar(value='desc')
        
        # Crear menú
        self.create_menu()
        
        self.create_widgets()
        self.load_notes()
        
    def create_menu(self):
        """Crea la barra de menú"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menú Archivo
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label='Archivo', menu=file_menu)
        file_menu.add_command(label='Nueva Nota', command=self.create_new_note, accelerator='Ctrl+N')
        file_menu.add_separator()
        file_menu.add_command(label='Salir', command=self.root.quit, accelerator='Alt+F4')
        
        # Menú Ayuda
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label='Ayuda', menu=help_menu)
        help_menu.add_command(label='Información de Uso y Límites', command=self.show_info)
        help_menu.add_separator()
        help_menu.add_command(label='Acerca de', command=self.show_about)
        
        # Atajos de teclado
        self.root.bind('<Control-n>', lambda e: self.create_new_note())
        
    def create_widgets(self):
        # Frame principal del header
        self.header_frame = ttkb.Frame(self.root, padding=15)
        self.header_frame.pack(fill=X)
        
        # Título
        self.title_label = ttkb.Label(
            self.header_frame,
            text='📝 BETNOTE',
            font=('Helvetica', 24, 'bold'),
            bootstyle='primary'
        )
        self.title_label.pack(side=LEFT)
        
        # Frame de controles (búsqueda + ordenamiento)
        self.controls_frame = ttkb.Frame(self.header_frame)
        self.controls_frame.pack(side=LEFT, padx=20, fill=X, expand=True)
        
        # Frame de búsqueda
        self.search_frame = ttkb.Frame(self.controls_frame)
        self.search_frame.pack(fill=X, pady=(0, 5))
        
        self.search_var = tk.StringVar()
        
        self.search_entry = ttkb.Entry(
            self.search_frame,
            textvariable=self.search_var,
            font=('Helvetica', 11),
            bootstyle='default'
        )
        self.search_entry.pack(fill=X, ipady=5)
        self.search_entry.insert(0, 'Buscar notas...')
        self.search_entry.bind('<FocusIn>', self.on_search_focus_in)
        self.search_entry.bind('<FocusOut>', self.on_search_focus_out)
        
        # Frame de ordenamiento
        self.sort_frame = ttkb.Frame(self.controls_frame)
        self.sort_frame.pack(fill=X)
        
        # Label ordenar por
        sort_label = ttkb.Label(self.sort_frame, text='Ordenar por:', font=('Helvetica', 9))
        sort_label.pack(side=LEFT, padx=(0, 5))
        
        # Combobox ordenar por
        self.sort_by_combo = ttkb.Combobox(
            self.sort_frame,
            textvariable=self.sort_by,
            values=['Fecha', 'Título'],
            state='readonly',
            font=('Helvetica', 9),
            width=12
        )
        self.sort_by_combo.pack(side=LEFT, padx=5)
        self.sort_by_combo.bind('<<ComboboxSelected>>', self.on_sort_changed)
        
        # Combobox orden (ascendente/descendente)
        self.sort_order_combo = ttkb.Combobox(
            self.sort_frame,
            textvariable=self.sort_order,
            values=['↓ Descendente', '↑ Ascendente'],
            state='readonly',
            font=('Helvetica', 9),
            width=15
        )
        self.sort_order_combo.pack(side=LEFT, padx=5)
        self.sort_order_combo.bind('<<ComboboxSelected>>', self.on_sort_changed)
        
        # Botones de acción
        self.refresh_btn = ttkb.Button(
            self.header_frame,
            text='🔄',
            command=self.load_notes,
            bootstyle='info-outline',
            width=3
        )
        self.refresh_btn.pack(side=RIGHT, padx=5)
        
        self.new_btn = ttkb.Button(
            self.header_frame,
            text='+ Nueva Nota',
            command=self.create_new_note,
            bootstyle='success',
            width=15
        )
        self.new_btn.pack(side=RIGHT, padx=5)
        
        # Canvas para las notas
        self.canvas_frame = ttkb.Frame(self.root)
        self.canvas_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        self.canvas = tk.Canvas(self.canvas_frame, highlightthickness=0)
        self.canvas.pack(side=LEFT, fill=BOTH, expand=True)
        
        self.scrollbar = ttkb.Scrollbar(
            self.canvas_frame,
            orient=VERTICAL,
            command=self.canvas.yview,
            bootstyle='default-round'
        )
        self.scrollbar.pack(side=RIGHT, fill=Y)
        
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.notes_container = tk.Frame(self.canvas, bg='#f8f9fa')
        self.canvas_window = self.canvas.create_window((0, 0), window=self.notes_container, anchor=NW)
        
        self.notes_container.bind('<Configure>', self.on_frame_configure)
        self.canvas.bind('<Configure>', self.on_canvas_configure)
        
        self.canvas.bind_all('<MouseWheel>', self.on_mousewheel)
        
        # Status bar
        self.status_frame = ttkb.Frame(self.root, padding=10)
        self.status_frame.pack(fill=X, side=BOTTOM)
        
        self.status_label = ttkb.Label(
            self.status_frame,
            text='Listo',
            font=('Helvetica', 9),
            bootstyle='secondary'
        )
        self.status_label.pack(side=LEFT)
        
        # Configurar trace después de crear todos los widgets
        self.search_var.trace_add('write', self.on_search)
        
    def on_search_focus_in(self, event):
        if self.search_entry.get() == 'Buscar notas...':
            self.search_entry.delete(0, END)
            
    def on_search_focus_out(self, event):
        if not self.search_entry.get():
            self.search_entry.insert(0, 'Buscar notas...')
            
    def on_search(self, *args):
        self.load_notes()
        
    def on_sort_changed(self, event=None):
        self.load_notes()
        
    def get_sort_params(self):
        """Convierte los valores de los combobox a parámetros de ordenamiento"""
        sort_by_map = {
            'Fecha': 'date',
            'Título': 'title'
        }
        
        order_map = {
            '↓ Descendente': 'desc',
            '↑ Ascendente': 'asc'
        }
        
        sort_by = sort_by_map.get(self.sort_by.get(), 'date')
        order = order_map.get(self.sort_order.get(), 'desc')
        
        return sort_by, order
        
    def on_frame_configure(self, event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))
        
    def on_canvas_configure(self, event):
        canvas_width = event.width
        self.canvas.itemconfig(self.canvas_window, width=canvas_width)
        
    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), 'units')
        
    def load_notes(self):
        query = self.search_var.get()
        if query == 'Buscar notas...':
            query = ''
            
        sort_by, order = self.get_sort_params()
        
        if query:
            notes = self.db.search_notes(query, sort_by, order)
        else:
            notes = self.db.get_all_notes(sort_by, order)
            
        self.display_notes(notes)
        self.status_label.config(text=f'{len(notes)} notas')
        
    def display_notes(self, notes):
        for widget in self.notes_container.winfo_children():
            widget.destroy()
            
        if not notes:
            empty_label = tk.Label(
                self.notes_container,
                text='No hay notas. ¡Crea una nueva!',
                font=('Helvetica', 14),
                bg='#f8f9fa',
                fg='#80868b'
            )
            empty_label.pack(pady=100)
            return
            
        row = 0
        col = 0
        max_cols = 4
        
        for note in notes:
            # Obtener archivos adjuntos de la nota
            attachments = self.db.get_attachments(note[0])
            
            card = NoteCard(
                self.notes_container,
                note,
                attachments,
                on_edit=self.edit_note,
                on_delete=self.delete_note,
                width=250
            )
            card.grid(row=row, column=col, padx=10, pady=10, sticky=NSEW)
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
                
        for i in range(max_cols):
            self.notes_container.columnconfigure(i, weight=1)
            
    def create_new_note(self):
        editor = NoteEditor(self.root, self.db)
        self.root.wait_window(editor)
        self.load_notes()
        
    def edit_note(self, note_id):
        editor = NoteEditor(self.root, self.db, note_id)
        self.root.wait_window(editor)
        self.load_notes()
        
    def delete_note(self, note_id):
        if messagebox.askyesno('Confirmar', '¿Estás seguro de que quieres eliminar esta nota?'):
            self.db.delete_note(note_id)
            self.load_notes()
    
    def show_about(self):
        """Muestra ventana Acerca de"""
        AboutDialog(self.root)
        
    def show_info(self):
        """Muestra ventana de información de uso y límites"""
        InfoDialog(self.root, self.db)

def main():
    root = ttkb.Window(themename='flatly')
    app = BetnoteApp(root)
    root.mainloop()

if __name__ == '__main__':
    main()
