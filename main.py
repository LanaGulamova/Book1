import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import datetime

# Файл для хранения тренировок
training_file = 'trainings.json'

def load_trainings():
    """Загружает записи тренировок из JSON файла."""
    if os.path.exists(training_file):
        with open(training_file, 'r') as f:
            return json.load(f)
    return []

def save_trainings(trainings):
    """Сохраняет записи тренировок в JSON файл."""
    with open(training_file, 'w') as f:
        json.dump(trainings, f)

def add_training():
    """Добавляет тренировку и обновляет таблицу."""
    date_str = date_entry.get().strip()
    workout_type = type_entry.get().strip()
    duration_str = duration_entry.get().strip()
    
    # Проверки на корректность ввода
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d").date()  # Проверка формата даты
    except ValueError:
        messagebox.showerror("Ошибка", "Дата должна быть в формате YYYY-MM-DD.")
        return

    if not workout_type:
        messagebox.showerror("Ошибка", "Тип тренировки не может быть пустым.")
        return
    
    try:
        duration = float(duration_str)
        if duration <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Длительность должна быть положительным числом.")
        return

    # Добавление тренировки в список
    training = {"date": date_str, "type": workout_type, "duration": duration}
    trainings = load_trainings()
    trainings.append(training)
    save_trainings(trainings)

    update_table()
    clear_inputs()  # Очистка полей ввода

def update_table(filtered_trainings=None):
    """Обновляет таблицу с тренировками."""
    for row in tree.get_children():
        tree.delete(row)

    if filtered_trainings is None:
        filtered_trainings = load_trainings()

    for training in filtered_trainings:
        tree.insert("", tk.END, values=(training["date"], training["type"], training["duration"]))

def filter_trainings():
    """Фильтрует тренировки по типу и дате."""
    filtered = []
    workout_type = type_filter_entry.get().strip()
    date_filter = date_filter_entry.get().strip()

    for training in load_trainings():
        if (workout_type in training["type"] or not workout_type) and (date_filter == training["date"] or not date_filter):
            filtered.append(training)

    update_table(filtered)

def clear_inputs():
    """Очищает поля ввода."""
    date_entry.delete(0, tk.END)
    type_entry.delete(0, tk.END)
    duration_entry.delete(0, tk.END)

# Создание GUI
root = tk.Tk()
root.title("Training Planner")

# Ввод даты
tk.Label(root, text="Дата (YYYY-MM-DD):").pack()
date_entry = tk.Entry(root)
date_entry.pack()

# Ввод типа тренировки
tk.Label(root, text="Тип тренировки:").pack()
type_entry = tk.Entry(root)
type_entry.pack()

# Ввод длительности
tk.Label(root, text="Длительность (в минутах):").pack()
duration_entry = tk.Entry(root)
duration_entry.pack()

# Кнопка добавления тренировки
add_button = tk.Button(root, text="Добавить тренировку", command=add_training)
add_button.pack()

# Фильтрация
tk.Label(root, text="Фильтр по типу:").pack()
type_filter_entry = tk.Entry(root)
type_filter_entry.pack()

tk.Label(root, text="Фильтр по дате (YYYY-MM-DD):").pack()
date_filter_entry = tk.Entry(root)
date_filter_entry.pack()

filter_button = tk.Button(root, text="Фильтровать", command=filter_trainings)
filter_button.pack()

# Таблица для отображения тренировок
columns = ("date", "type", "duration")
tree = ttk.Treeview(root, columns=columns, show='headings')
tree.heading("date", text="Дата")
tree.heading("type", text="Тип тренировки")
tree.heading("duration", text="Длительность (мин)")

tree.pack()

# Обновляем таблицу при запуске
update_table()

root.mainloop()