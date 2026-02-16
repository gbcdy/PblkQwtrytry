"""Модуль для конвертации HEIC изображений в JPG."""

import os
from pathlib import Path
from PIL import Image
import piexif
import pillow_heif


# Регистрируем HEIF-формат в Pillow
pillow_heif.register_heif_opener()


def convert_heic_to_jpg(input_path: Path, output_path: Path):
    """Конвертирует HEIC файл в JPG, сохраняя EXIF данные."""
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


def process_folder(folder_path: Path, progress_callback=None, total_files=None):
    """Обрабатывает все HEIC файлы в папке и конвертирует их в JPG."""
    output_folder = folder_path / "HEIC_to_JPG"
    output_folder.mkdir(exist_ok=True)

    heic_files = list(folder_path.rglob("*.heic")) + list(folder_path.rglob("*.HEIC"))

    if not heic_files:
        return "В выбранной папке нет файлов HEIC."

    total = len(heic_files)
    if total_files is not None:
        total_files.set(total)

    for i, heic_path in enumerate(heic_files, 1):
        try:
            # Сохраняем то же имя, но с расширением .jpg
            rel_path = heic_path.relative_to(folder_path)
            jpg_path = output_folder / rel_path.with_suffix(".jpg")
            jpg_path.parent.mkdir(parents=True, exist_ok=True)

            convert_heic_to_jpg(heic_path, jpg_path)

            # Обновляем прогресс
            if progress_callback is not None:
                progress_callback(i)

        except Exception as e:
            print(f"Не удалось обработать {heic_path.name}: {e}")
            continue

    return f"Конвертация завершена!\nСохранено в:\n{output_folder}"