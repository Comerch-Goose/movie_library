import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime


class MovieLibrary:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library - Личная кинотека")
        self.root.geometry("900x600")
        self.root.resizable(True, True)

        # Файл для хранения данных
        self.data_file = "movies.json"

        # Загрузка данных
        self.movies = self.load_data()

        # Создание GUI
        self.create_input_frame()
        self.create_filter_frame()
        self.create_table_frame()

        # Обновление таблицы
        self.refresh_table()

    def load_data(self):
        """Загрузка данных из JSON файла"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []

    def save_data(self):
        """Сохранение данных в JSON файл"""
        with open(self.data_file, 'w', encoding='utf-8') as file:
            json.dump(self.movies, file, ensure_ascii=False, indent=4)

    def create_input_frame(self):
        """Создание формы для ввода данных"""
        input_frame = ttk.LabelFrame(self.root, text="Добавление фильма", padding=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        # Поля ввода
        ttk.Label(input_frame, text="Название:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.title_entry = ttk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Жанр:").grid(row=0, column=2, sticky="w", padx=5, pady=5)
        self.genre_entry = ttk.Entry(input_frame, width=20)
        self.genre_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(input_frame, text="Год выпуска:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.year_entry = ttk.Entry(input_frame, width=10)
        self.year_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Рейтинг (0-10):").grid(row=1, column=2, sticky="w", padx=5, pady=5)
        self.rating_entry = ttk.Entry(input_frame, width=10)
        self.rating_entry.grid(row=1, column=3, padx=5, pady=5)

        # Кнопка добавления
        add_btn = ttk.Button(input_frame, text="Добавить фильм", command=self.add_movie)
        add_btn.grid(row=1, column=4, padx=20, pady=5)

    def create_filter_frame(self):
        """Создание панели фильтрации"""
        filter_frame = ttk.LabelFrame(self.root, text="Фильтрация", padding=10)
        filter_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(filter_frame, text="Фильтр по жанру:").grid(row=0, column=0, padx=5, pady=5)
        self.filter_genre = ttk.Entry(filter_frame, width=20)
        self.filter_genre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(filter_frame, text="Фильтр по году:").grid(row=0, column=2, padx=5, pady=5)
        self.filter_year = ttk.Entry(filter_frame, width=10)
        self.filter_year.grid(row=0, column=3, padx=5, pady=5)

        filter_btn = ttk.Button(filter_frame, text="Применить фильтр", command=self.apply_filter)
        filter_btn.grid(row=0, column=4, padx=20, pady=5)

        reset_btn = ttk.Button(filter_frame, text="Сбросить фильтр", command=self.reset_filter)
        reset_btn.grid(row=0, column=5, padx=5, pady=5)

    def create_table_frame(self):
        """Создание таблицы для отображения фильмов"""
        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Создание Treeview
        columns = ("Название", "Жанр", "Год", "Рейтинг")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)

        # Настройка колонок
        self.tree.heading("Название", text="Название")
        self.tree.heading("Жанр", text="Жанр")
        self.tree.heading("Год", text="Год")
        self.tree.heading("Рейтинг", text="Рейтинг")

        self.tree.column("Название", width=300)
        self.tree.column("Жанр", width=150)
        self.tree.column("Год", width=100)
        self.tree.column("Рейтинг", width=100)

        # Скроллбар
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Кнопка удаления
        delete_btn = ttk.Button(self.root, text="Удалить выбранный фильм", command=self.delete_movie)
        delete_btn.pack(pady=5)

    def add_movie(self):
        """Добавление нового фильма"""
        title = self.title_entry.get().strip()
        genre = self.genre_entry.get().strip()
        year = self.year_entry.get().strip()
        rating = self.rating_entry.get().strip()

        # Проверка заполнения полей
        if not all([title, genre, year, rating]):
            messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля!")
            return

        # Проверка года
        try:
            year_int = int(year)
            current_year = datetime.now().year
            if year_int < 1888 or year_int > current_year:
                messagebox.showerror("Ошибка", f"Год должен быть между 1888 и {current_year}!")
                return
        except ValueError:
            messagebox.showerror("Ошибка", "Год должен быть числом!")
            return

        # Проверка рейтинга
        try:
            rating_float = float(rating)
            if rating_float < 0 or rating_float > 10:
                messagebox.showerror("Ошибка", "Рейтинг должен быть от 0 до 10!")
                return
        except ValueError:
            messagebox.showerror("Ошибка", "Рейтинг должен быть числом!")
            return

        # Добавление фильма
        movie = {
            "название": title,
            "жанр": genre,
            "год": year_int,
            "рейтинг": rating_float
        }

        self.movies.append(movie)
        self.save_data()
        self.refresh_table()

        # Очистка полей
        self.title_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.rating_entry.delete(0, tk.END)

        messagebox.showinfo("Успех", f"Фильм '{title}' добавлен!")

    def delete_movie(self):
        """Удаление выбранного фильма"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите фильм для удаления!")
            return

        # Получение названия фильма
        item = self.tree.item(selected[0])
        movie_title = item['values'][0]

        # Подтверждение удаления
        if messagebox.askyesno("Подтверждение", f"Удалить фильм '{movie_title}'?"):
            # Поиск и удаление фильма
            for i, movie in enumerate(self.movies):
                if movie["название"] == movie_title:
                    del self.movies[i]
                    break

            self.save_data()
            self.refresh_table()
            messagebox.showinfo("Успех", "Фильм удален!")

    def apply_filter(self):
        """Применение фильтров"""
        genre_filter = self.filter_genre.get().strip().lower()
        year_filter = self.filter_year.get().strip()

        filtered_movies = self.movies.copy()

        # Фильтр по жанру
        if genre_filter:
            filtered_movies = [m for m in filtered_movies if genre_filter in m["жанр"].lower()]

        # Фильтр по году
        if year_filter:
            try:
                year_int = int(year_filter)
                filtered_movies = [m for m in filtered_movies if m["год"] == year_int]
            except ValueError:
                messagebox.showerror("Ошибка", "Год для фильтрации должен быть числом!")
                return

        self.display_movies(filtered_movies)

    def reset_filter(self):
        """Сброс фильтров"""
        self.filter_genre.delete(0, tk.END)
        self.filter_year.delete(0, tk.END)
        self.refresh_table()

    def refresh_table(self):
        """Обновление таблицы со всеми фильмами"""
        self.display_movies(self.movies)

    def display_movies(self, movies):
        """Отображение фильмов в таблице"""
        # Очистка таблицы
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Добавление фильмов
        for movie in movies:
            self.tree.insert("", "end", values=(
                movie["название"],
                movie["жанр"],
                movie["год"],
                f"{movie['рейтинг']:.1f}"
            ))


def main():
    root = tk.Tk()
    app = MovieLibrary(root)
    root.mainloop()


if __name__ == "__main__":
    main()