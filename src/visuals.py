import csv
import os
import numpy as np
import matplotlib.pyplot as plt


# --- 1. Функция для загрузки данных ---
def load_data(filepath):
    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return list(reader)


if __name__ == "__main__":
    # Настраиваем пути
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, '..', 'data', 'source.csv')
    charts_dir = os.path.join(current_dir, '..', 'charts')

    # Создаем папку для графиков, если её нет
    os.makedirs(charts_dir, exist_ok=True)

    # Загружаем данные
    data = load_data(data_path)

    # ==========================================
    # БЛОК NUMPY (4 балла)
    # ==========================================
    print("--- NUMPY БЛОК ---")

    # 1. Берем числа из CSV и делаем массив NumPy
    # Собираем продажи (Global_Sales) в список и превращаем в массив
    sales_list = [float(row['Global_Sales']) for row in data]
    values = np.array(sales_list)

    print(f"Форма массива (shape): {values.shape}")  # Сколько значений
    print(f"Среднее (mean): {values.mean():.2f}")
    print(f"Максимум (max): {values.max():.2f}")

    # 2. Фильтрация (маска)
    # Находим игры, продажи которых выше среднего
    above_average = values[values > values.mean()]
    print(f"Количество значений выше среднего: {len(above_average)}")

    # 3. Собираем таблицу из двух числовых столбцов
    # Возьмем NA_Sales (Северная Америка) и EU_Sales (Европа)
    na_sales = [float(row['NA_Sales']) for row in data]
    eu_sales = [float(row['EU_Sales']) for row in data]

    # np.column_stack склеивает два одномерных массива в таблицу (два столбца)
    table = np.column_stack((na_sales, eu_sales))

    print(f"\nФорма таблицы (table.shape): {table.shape}")  # (кол-во строк, 2)
    print("Срез: первые три строки и два столбца:")
    print(table[3, :2])  # Выведет первые 3 строки, все 2 столбца

    # ==========================================
    # БЛОК MATPLOTLIB (5 баллов)
    # ==========================================
    print("\n--- Построение графиков ---")

    # 1. Линейный график: Продажи по годам
    # Сначала соберем данные по годам
    year_sales = {}
    for row in data:
        year = row['Year']
        if year == 'N/A' or year == '':
            continue
        sales = float(row['Global_Sales'])
        year_sales[year] = year_sales.get(year, 0.0) + sales

    # Сортируем по годам
    sorted_years = sorted(year_sales.keys())
    sales_by_year = [year_sales[y] for y in sorted_years]

    fig, ax = plt.subplots()
    ax.plot(sorted_years, sales_by_year, marker='o', color='blue')
    ax.set_title("Динамика продаж видеоигр по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Суммарные продажи (млн)")
    # Поворачиваем подписи годов, чтобы не накладывались
    plt.xticks(rotation=45)
    fig.savefig(os.path.join(charts_dir, "line_sales_by_year.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)  # Закрываем фигуру, чтобы не забивать память

    # 2. Столбчатая диаграмма: Продажи по жанрам
    genre_sales = {}
    for row in data:
        genre = row['Genre']
        sales = float(row['Global_Sales'])
        genre_sales[genre] = genre_sales.get(genre, 0.0) + sales

    # Сортируем жанры по убыванию продаж
    sorted_genres = sorted(genre_sales.items(), key=lambda x: x[1], reverse=True)
    genres = [item[0] for item in sorted_genres]
    genre_values = [item[1] for item in sorted_genres]

    fig, ax = plt.subplots()
    ax.bar(genres, genre_values, color='green')
    ax.set_title("Выручка по жанрам видеоигр")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Выручка (млн)")
    # На столбчатой диаграмме ось Y должна начинаться с нуля (требование)
    ax.set_ylim(bottom=0)
    plt.xticks(rotation=45)
    fig.savefig(os.path.join(charts_dir, "bar_sales_by_genre.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма: Распределение числового столбца (продажи)
    fig, ax = plt.subplots()
    ax.hist(values, bins=50, color='purple', edgecolor='black')
    ax.set_title("Распределение продаж игр (Global_Sales)")
    ax.set_xlabel("Продажи (млн)")
    ax.set_ylabel("Количество игр")
    fig.savefig(os.path.join(charts_dir, "hist_sales_distribution.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точечная диаграмма (Scatter): NA_Sales vs EU_Sales
    fig, ax = plt.subplots()
    ax.scatter(na_sales, eu_sales, alpha=0.5, color='red')
    ax.set_title("Сравнение продаж: Северная Америка vs Европа")
    ax.set_xlabel("Продажи в NA (млн)")
    ax.set_ylabel("Продажи в EU (млн)")
    fig.savefig(os.path.join(charts_dir, "scatter_na_eu.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("Все 4 графика успешно сохранены в папку 'charts/'!")