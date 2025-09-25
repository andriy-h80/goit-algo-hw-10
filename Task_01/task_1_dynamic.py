
# Маємо набір монет [50, 25, 10, 5, 2, 1].
# Уявіть, що ви розробляєте систему для касового апарату, яка повинна визначити оптимальний спосіб видачі решти покупцеві.

# Функція динамічного програмування find_min_coins.
# Ця функція також повинна приймати суму для видачі решти та використовувати метод динамічного програмування,
# щоб знайти мінімальну кількість монет, необхідних для формування цієї суми.
# Функція повинна повертати словник із номіналами монет та їх кількістю для досягнення заданої суми найефективнішим способом.
# Наприклад, для суми 113 це буде словник {1: 1, 2: 1, 10: 1, 50: 2}


def find_min_coins(sum_):
    # індекс - це сума
    min_coins_required = [0] + [float("inf")] * sum_  # мінімальна кількість монет
    last_coin_used = [0] * (sum_ + 1)  # остання монета для цієї суми

    for amount in range(1, sum_ + 1):
        for coin in coins:
            if amount >= coin and min_coins_required[amount - coin] + 1 < min_coins_required[amount]:
                min_coins_required[amount] = min_coins_required[amount - coin] + 1
                last_coin_used[amount] = coin

    count_coins = {}
    current_sum = sum_
    while current_sum > 0:
        coin = last_coin_used[current_sum]
        count_coins[coin] = count_coins.get(coin, 0) + 1
        current_sum = current_sum - coin

    return count_coins


if __name__ == "__main__":

    coins = [50, 25, 10, 5, 2, 1]

    result_1 = find_min_coins(53)
    result_2 = find_min_coins(87)
    result_3 = find_min_coins(113)

    print(result_1)
    print(result_2)
    print(result_3)
