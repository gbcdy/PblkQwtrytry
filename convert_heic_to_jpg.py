import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from PIL import Image
import piexif
import pillow_heif

# Регистрируем HEIF-формат в Pillow
pillow_heif.register_heif_opener()

def convert_heic_to_jpg(input_path: Path, output_path: Path):
    try:
        # Открываем HEIC
        with Image.open(input_path) as img:
            # Получаем EXIF (если есть)
            exif_data = None
            if "exif" in img.info:
                exif_bytes = img.info["exif"]
                try:
                    exif_dict = piexif.load(exif_bytes)
                    # Некоторые HEIC-файлы содержат EXIF без корректного заголовка — принудительно добавим, если нужно
                    exif_data = exif_bytes
                except Exception as e:
                    print(f"⚠️ Не удалось загрузить EXIF из {input_path.name}: {e}")

            # Конвертируем в RGB (JPG не поддерживает альфа-канал)
            if img.mode in ("RGBA", "LA", "P"):
                background = Image.new("RGB", img.size, (255, 255, 255))
                if img.mode == "P":
                    img = img.convert("RGBA")
                background.paste(img, mask=img.split()[-1] if img.mode.endswith("A") else None)
                img = background
            elif img.mode != "RGB":
                img = img.convert("RGB")

            # Сохраняем JPG с EXIF (если есть)
            save_kwargs = {"quality": 95, "subsampling": 0}
            if exif_data:
                save_kwargs["exif"] = exif_data

            img.save(output_path, "JPEG", **save_kwargs)

    except Exception as e:
        raise RuntimeError(f"Ошибка при конвертации {input_path}: {e}")


def process_folder(folder_path: Path):
    output_folder = folder_path / "HEIC_to_JPG"
    output_folder.mkdir(exist_ok=True)

    heic_files = list(folder_path.rglob("*.heic")) + list(folder_path.rglob("*.HEIC"))

    if not heic_files:
        messagebox.showinfo("Готово", "В выбранной папке нет файлов HEIC.")
        return

    total = len(heic_files)
    progress["maximum"] = total
    progress["value"] = 0

    for i, heic_path in enumerate(heic_files, 1):
        try:
            # Сохраняем то же имя, но с расширением .jpg
            rel_path = heic_path.relative_to(folder_path)
            jpg_path = output_folder / rel_path.with_suffix(".jpg")
            jpg_path.parent.mkdir(parents=True, exist_ok=True)

            convert_heic_to_jpg(heic_path, jpg_path)

            # Обновляем прогресс
            progress["value"] = i
            root.update_idletasks()

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось обработать {heic_path.name}:\n{e}")
            continue

    messagebox.showinfo("Готово", f"Конвертация завершена!\nСохранено в:\n{output_folder}")


def select_folder():
    folder = filedialog.askdirectory(title="Выберите папку с HEIC-файлами")
    if folder:
        folder_path = Path(folder)
        process_folder(folder_path)


# === GUI ===
root = tk.Tk()
root.title("HEIC → JPG Конвертер")
root.geometry("400x180")
root.resizable(False, False)

label = tk.Label(root, text="Конвертер HEIC → JPG\n(сохраняет EXIF, дату, геолокацию)", font=("Arial", 12))
label.pack(pady=15)

btn = tk.Button(root, text="Выбрать папку", command=select_folder, font=("Arial", 10), width=20, height=2)
btn.pack(pady=10)

progress = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress.pack(pady=10)

footer = tk.Label(root, text="© 2025 | Для Windows/macOS/Linux", font=("Arial", 8), fg="gray")
footer.pack(side="bottom", pady=5)

root.mainloop()