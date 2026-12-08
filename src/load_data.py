import csv
import os


def load_data(filepath):
    """Читает CSV файл и возвращает список словарей."""
    # Проверяем, существует ли файл
    if not os.path.exists(filepath):
        print(f"Ошибка: Файл по пути {filepath} не найден!")
        return []

    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        data = list(reader)
        return data


if __name__ == "__main__":
    # Формируем путь к файлу относительно текущего скрипта
    # (поднимаемся на уровень выше из src и заходим в data)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, '..', 'data', 'source.csv')

    data = load_data(file_path)

    if data:
        print(f"Успешно прочитано строк: {len(data)}")
        print("Названия колонок:")
        # Выводим все заголовки колонок из первой строки
        for column in data[0].keys():
            print(f" - {column}")

        print("\nПервая строка для примера:")
        print(data[0])