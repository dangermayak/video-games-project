import csv
import os


# --- 1. Функция для загрузки данных (копируем из прошлого шага, чтобы файл работал автономно) ---
def load_data(filepath):
    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return list(reader)


# --- 2. Функции для подсчетов ---

def count_rows(data):
    """1. Сколько строк прочитано из файла."""
    return len(data)


def get_total_sales(data):
    """2. Сумму одного выбранного числового столбца (Global_Sales)."""
    total = 0.0
    for row in data:
        # Преобразуем строку в число с плавающей точкой
        total += float(row['Global_Sales'])
    return total


def get_best_genre(data):
    """3. Категорию с самым большим значением (по суммарным продажам)."""
    genre_sales = {}
    for row in data:
        genre = row['Genre']
        sales = float(row['Global_Sales'])
        # Если жанра нет в словаре, добавляем его со значением 0
        if genre not in genre_sales:
            genre_sales[genre] = 0.0
        genre_sales[genre] += sales

    # Находим жанр с максимальной суммой
    best_genre = max(genre_sales, key=genre_sales.get)
    return best_genre, genre_sales[best_genre]


def get_sales_by_year(data):
    """4. Значения по годам (считаем общие продажи за каждый год)."""
    year_sales = {}
    for row in data:
        year = row['Year']
        if year == 'N/A' or year == '':  # Пропускаем строки без года
            continue
        sales = float(row['Global_Sales'])
        if year not in year_sales:
            year_sales[year] = 0.0
        year_sales[year] += sales
    return year_sales


def compare_platforms(data, platform1, platform2):
    """5. Сравнение двух групп (например, продажи на двух платформах)."""
    p1_sales = 0.0
    p2_sales = 0.0
    for row in data:
        if row['Platform'] == platform1:
            p1_sales += float(row['Global_Sales'])
        elif row['Platform'] == platform2:
            p2_sales += float(row['Global_Sales'])
    return p1_sales, p2_sales


def get_average_sales_per_game(data):
    """6. Ещё одно число, которого нет в CSV (средние продажи на одну игру)."""
    total_games = len(data)
    total_sales = get_total_sales(data)
    if total_games == 0:
        return 0
    return total_sales / total_games


# --- 3. Запись результатов в файл ---

def write_answers(results, filepath):
    with open(filepath, mode='w', encoding='utf-8') as file:
        for line in results:
            file.write(line + '\n')


if __name__ == "__main__":
    # Настраиваем пути
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, '..', 'data', 'source.csv')
    result_path = os.path.join(current_dir, '..', 'results', 'answers.txt')

    # 1. Загружаем данные
    data = load_data(data_path)

    if data:
        # 2. Делаем расчеты
        rows_count = count_rows(data)
        total_sales = get_total_sales(data)
        best_genre, best_genre_sales = get_best_genre(data)
        # Выберем пару платформ для сравнения: PlayStation 4 (PS4) и Xbox One (XOne)
        ps4_sales, xone_sales = compare_platforms(data, 'PS4', 'XOne')
        avg_sales = get_average_sales_per_game(data)

        # Достанем продажи за 2010 год для примера
        year_sales = get_sales_by_year(data)
        sales_2010 = year_sales.get('2010', 0)

        # 3. Формируем красивый список ответов
        answers = [
            f"Строк в файле: {rows_count}",
            f"Общая сумма продаж (Global_Sales): {total_sales:.2f} млн.",
            f"Самая доходная категория (жанр): {best_genre} ({best_genre_sales:.2f} млн.)",
            f"Продажи в 2010 году: {sales_2010:.2f} млн.",
            f"Сравнение платформ: PS4 продала на {ps4_sales:.2f} млн., а XOne на {xone_sales:.2f} млн.",
            f"Средние продажи на одну игру: {avg_sales:.2f} млн."
        ]

        # 4. Выводим в консоль и записываем в файл
        print("--- РЕЗУЛЬТАТЫ РАСЧЕТОВ ---")
        for ans in answers:
            print(ans)

        # Создаем папку results, если её нет
        os.makedirs(os.path.dirname(result_path), exist_ok=True)

        write_answers(answers, result_path)
        print(f"\nРезультаты успешно записаны в файл: {result_path}")