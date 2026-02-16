"""Основной модуль запуска приложения."""

import tkinter as tk
from src.gui.main_window import HEICConverterApp


def main():
    """Запуск основного окна приложения."""
    root = tk.Tk()
    app = HEICConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()