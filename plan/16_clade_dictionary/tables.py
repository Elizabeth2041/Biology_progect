"""Чтение наших таблиц - текстовых файлов, где столбцы разделены табуляцией."""


def read_table(filename):
    """Читает таблицу из текстового файла.

    Возвращает список строк таблицы; каждая строка - список столбцов.
    """
    rows = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue                     # пустые строки и комментарии пропускаем
            rows.append(line.split("\t"))
    return rows
