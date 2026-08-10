expenses = [1600, 1300, 1200, 700, 900, 1000, 2500]

expenses_sum = sum(expenses)
expenses_max = max(expenses)
expenses_min = min(expenses)
expenses_mean = expenses_sum / len(expenses)

expenses_result = (f"Минимум - {expenses_min}, Максимум - {expenses_max}, Сумма - {expenses_sum}")
print(expenses_result)