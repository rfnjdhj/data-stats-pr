import sys
import os
import math


def read_numbers(file_path):
    numbers = []
    if not os.path.exists(file_path):
        print(f"错误：文件 '{file_path}' 不存在")
        sys.exit(1)
    
    if os.path.getsize(file_path) == 0:
        print(f"警告：文件 '{file_path}' 为空")
        return numbers
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                num = float(line)
                numbers.append(num)
            except ValueError:
                print(f"警告：第 {line_num} 行包含非数字内容 '{line}'，已跳过")
    
    return numbers


def calculate_mean(numbers):
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    
    if n % 2 == 1:
        return sorted_nums[mid]
    else:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2


def calculate_std_dev(numbers, mean):
    n = len(numbers)
    sum_sq_diff = sum((x - mean) ** 2 for x in numbers)
    population_variance = sum_sq_diff / n
    return math.sqrt(population_variance)


def main():
    if len(sys.argv) != 2:
        print("用法：python data_stats.py 文件路径")
        print("示例：python data_stats.py data.txt")
        sys.exit(1)
    
    file_path = sys.argv[1]
    numbers = read_numbers(file_path)
    
    if not numbers:
        print("错误：没有有效数字可以分析")
        sys.exit(1)
    
    count = len(numbers)
    total_sum = sum(numbers)
    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    min_val = min(numbers)
    max_val = max(numbers)
    std_dev = calculate_std_dev(numbers, mean)
    
    print("-" * 40)
    print(f"总数 (count): {count}")
    print(f"总和 (sum): {total_sum:.2f}")
    print(f"平均值 (mean): {mean:.2f}")
    print(f"中位数 (median): {median:.2f}")
    print(f"最小值 (min): {min_val:.2f}")
    print(f"最大值 (max): {max_val:.2f}")
    print(f"标准差 (std dev): {std_dev:.2f}")
    print("-" * 40)


if __name__ == "__main__":
    main()
