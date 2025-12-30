# 这是一个简单的 Python 程序，计算从 1 到 10 的和;

def calculate_sum():
    total = 0
    for i in range(1, 11):
        total += i
    return total

if __name__ == "__main__":
    result = calculate_sum()
    print(f"从 1 到 10 的和是: {result}")
