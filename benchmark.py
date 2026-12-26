import time

from algorithms.bubble import bubble
from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithms.merge import merge_result


def benchmark(sort_func, arr):
    '''Возвращает среднее время сортировки за 5 запусков в секундах'''
    total = 0
    for i in range(5):
        copy_arr = arr.copy()
        start = time.time()
        sort_func(copy_arr)
        end = time.time()
        total += end - start
    return total / 5


if __name__ == "__main__":
    generators = [
        ("Случайный", generate_random),
        ("По возрастанию", generate_sorted),
        ("По убыванию", generate_reversed),
        ("Почти отсортированный", generate_nearly_sorted),
        ("С дубликатами", generate_duplicates)
    ]

    with open("results.csv", "w", encoding="utf-8") as file:
        file.write("Тип списка,Размер,Bubble,Merge\n")

        for name, generate in generators:
            for n in [100, 1000, 10000]:
                arr = generate(n, 5)
                t1 = benchmark(bubble, arr)
                t2 = benchmark(merge_result, arr)
                file.write(f"{name},{n},{t1},{t2}\n")
