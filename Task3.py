import sys


def parse_log_line(line: str) -> dict:
    """
    Парсить один рядок логу у словник з ключами:
    date, time, level, message
    """
    parts = line.strip().split(" ", 3)
    
    if len(parts) < 4:
        return None
    date, time, level, message = parts
    
    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message
    }


def load_logs(file_path: str) -> list:
    """
    Зчитує лог-файл і повертає список записів у форматі словників.
    """
    logs = []
    try:
        with open(file_path, "r") as f:
            for line in f:
                log_entry = parse_log_line(line)
                if log_entry:
                    logs.append(log_entry)
    except FileNotFoundError:
        print(f"Файл '{file_path}' не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        sys.exit(1)
    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Повертає список логів лише з певним рівнем (без урахування регістру).
    Використовує функцію filter() — приклад функціонального програмування.
    """
    level = level.upper()
    return list(filter(lambda log: log["level"] == level, logs))


def count_logs_by_level(logs: list) -> dict:
    """
    Підраховує кількість записів для кожного рівня логування.
    """
    counts = {}
    for log in logs:
        level = log["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts


def display_log_counts(counts: dict):
    """
    Виводить таблицю зі статистикою логів.
    """
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<17}| {count}")


def main():
    """
    Основна функція програми.
    Приймає аргументи командного рядка:
    1 — шлях до лог-файлу
    2 — (необов’язково) рівень логування для фільтрації
    """
    if len(sys.argv) < 2:
        print("Використання: python3 Task_3.py path/to/logfile.log log_level")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_filter:
        filtered_logs = filter_logs_by_level(logs, level_filter)
        print(f"\nДеталі логів для рівня '{level_filter.upper()}':")
        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()