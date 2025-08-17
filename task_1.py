import random
import time
import matplotlib.pyplot as plt


def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Випадковий вибір опорного елемента
    pivot = random.choice(arr)
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return randomized_quick_sort(left) + middle + randomized_quick_sort(right)


def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr

    # Фіксований вибір опорного елемента (середній елемент)
    pivot = arr[len(arr) // 2]
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return deterministic_quick_sort(left) + middle + deterministic_quick_sort(right)


def measure_avg_execution_time(sort_function, arr, repetitions=5):
    times = []
    
    for _ in range(repetitions):
        # Створюємо копію масиву для кожного тесту
        test_arr = arr.copy()
        
        start_time = time.time()
        sort_function(test_arr)
        end_time = time.time()
        
        times.append(end_time - start_time)
    
    return sum(times) / len(times)


def generate_test_arrays() :
    sizes = [10_000, 50_000, 100_000, 500_000]
    arrays = {}
    
    for size in sizes:
        arrays[size] = [random.randint(1, 1_000_000) for _ in range(size)]
    
    return arrays


def table_results(sizes, randomized_times, deterministic_times):
    print("Таблиця результатів:")
    print("=" * 70)
    print(f"{'Розмір':<10} {'Рандомізований':<15} {'Детермінований':<15} {'Різниця':<15}")
    print("-" * 70)
    
    for i in range(len(sizes)):
        diff = abs(randomized_times[i] - deterministic_times[i])
        print(f"{sizes[i]:<10} {randomized_times[i]:<15.4f} {deterministic_times[i]:<15.4f} {diff:<15.4f}")
    

def plot_results(sizes, randomized_times, deterministic_times):
    plt.figure(figsize=(12, 8))
    
    plt.subplot(2, 1, 1)
    plt.plot(sizes, randomized_times, 'bo-', label='Рандомізований QuickSort', linewidth=2, markersize=8)
    plt.plot(sizes, deterministic_times, 'ro-', label='Детермінований QuickSort', linewidth=2, markersize=8)
    plt.xlabel('Розмір масиву')
    plt.ylabel('Час виконання (секунди)')
    plt.title('Порівняння продуктивності алгоритмів QuickSort')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def main():
    test_arrays = generate_test_arrays()
    
    sizes = []
    randomized_times = []
    deterministic_times = []
    
    for size, arr in test_arrays.items():
        print(f"Розмір масиву: {size}")
        
        # Тест рандомізованого QuickSort
        rand_time = measure_avg_execution_time(randomized_quick_sort, arr)
        randomized_times.append(rand_time)
        print(f"   Рандомізований QuickSort: {rand_time:.4f} секунд")
        
        # Тест детермінованого QuickSort
        det_time = measure_avg_execution_time(deterministic_quick_sort, arr)
        deterministic_times.append(det_time)
        print(f"   Детермінований QuickSort: {det_time:.4f} секунд")
        
        sizes.append(size)
        print()
    
    # Створення таблиці результатів
    table_results(sizes, randomized_times, deterministic_times)

    # Побудова графіка
    plot_results(sizes, randomized_times, deterministic_times)
    
    # Аналіз результатів
    print("\n" + "=" * 70)
    print("АНАЛІЗ РЕЗУЛЬТАТІВ:")
    print("=" * 70)
    
    avg_rand = sum(randomized_times) / len(randomized_times)
    avg_det = sum(deterministic_times) / len(deterministic_times)
    
    print(f"Середній час рандомізованого QuickSort: {avg_rand:.4f} секунд")
    print(f"Середній час детермінованого QuickSort: {avg_det:.4f} секунд")
    
    if avg_rand < avg_det:
        print(f"Рандомізований QuickSort в середньому швидший на {((avg_det - avg_rand) / avg_det * 100):.2f}%")
    else:
        print(f"Детермінований QuickSort в середньому швидший на {((avg_rand - avg_det) / avg_rand * 100):.2f}%")


if __name__ == "__main__":
    main()