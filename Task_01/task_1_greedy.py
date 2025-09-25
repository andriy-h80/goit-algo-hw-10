
# Маємо набір монет [50, 25, 10, 5, 2, 1].
# Уявіть, що ви розробляєте систему для касового апарату, яка повинна визначити оптимальний спосіб видачі решти покупцеві.

# Функція жадібного алгоритму find_coins_greedy.
# Ця функція повинна приймати суму, яку потрібно видати покупцеві,
# і повертати словник із кількістю монет кожного номіналу, що використовуються для формування цієї суми.
# Алгоритм повинен бути жадібним, тобто спочатку вибирати найбільш доступні номінали монет.
# Наприклад, для суми 113 це буде словник {50: 2, 10: 1, 2: 1, 1: 1}.


def find_coins_greedy(sum_: int):
    count_coins = {}
    for coin in coins:
        count = sum_ // coin
        if count > 0:
            count_coins[coin] = count
        sum_ = sum_ - coin * count
    return count_coins


if __name__ == "__main__":

    coins = [50, 25, 10, 5, 2, 1]

    result_1 = find_coins_greedy(53)
    result_2 = find_coins_greedy(87)
    result_3 = find_coins_greedy(113)

    print(result_1)
    print(result_2)
    print(result_3)
