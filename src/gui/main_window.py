"""Модуль с графическим интерфейсом приложения."""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from src.utils.image_converter import process_folder


class HEICConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HEIC → JPG Конвертер")
        self.root.geometry("400x180")
        self.root.resizable(False, False)

        self.setup_ui()

    def setup_ui(self):
        """Настройка пользовательского интерфейса."""
        label = tk.Label(
            self.root, 
            text="Конвертер HEIC → JPG\n(сохраняет EXIF, дату, геолокацию)", 
            font=("Arial", 12)
        )
        label.pack(pady=15)

        btn = tk.Button(
            self.root, 
            text="Выбрать папку", 
            command=self.select_folder, 
            font=("Arial", 10), 
            width=20, 
            height=2
        )
        btn.pack(pady=10)

        self.progress = ttk.Progressbar(
            self.root, 
            orient="horizontal", 
            length=300, 
            mode="determinate"
        )
        self.progress.pack(pady=10)

        footer = tk.Label(
            self.root, 
            text="© 2025 | Для Windows/macOS/Linux", 
            font=("Arial", 8), 
            fg="gray"
        )
        footer.pack(side="bottom", pady=5)

    def select_folder(self):
        """Выбор папки с HEIC файлами."""
        folder = filedialog.askdirectory(title="Выберите папку с HEIC-файлами")
        if folder:
            folder_path = Path(folder)
            self.process_folder_threaded(folder_path)

    def process_folder_threaded(self, folder_path):
        """Обработка папки в отдельном потоке."""
        import threading
        thread = threading.Thread(target=self.process_folder, args=(folder_path,))
        thread.start()

    def process_folder(self, folder_path):
        """Обработка папки с обновлением прогресса."""
        # Блокируем кнопку во время обработки
        self.root.children['!button'].config(state='disabled')
        
        # Обновляем прогресс
        def update_progress(value):
            self.progress['value'] = value
            self.root.update_idletasks()
            
        def set_total(total):
            self.progress['maximum'] = total
            
        try:
            result = process_folder(
                folder_path, 
                progress_callback=update_progress,
                total_files=set_total
            )
            messagebox.showinfo("Готово", result)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")
        finally:
            # Разблокируем кнопку после завершения
            self.root.children['!button'].config(state='normal')
            # Сбрасываем прогресс
            self.progress['value'] = 0