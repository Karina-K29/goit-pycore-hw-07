import time

coins = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):
    """Жадібний алгоритм для видачі решти"""
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            if count > 0:
                result[coin] = count
                amount -= count * coin
    return result


def find_min_coins(amount):
    """Динамічне програмування"""
    if amount == 0:
        return {}
    
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    prev_coin = [-1] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev_coin[i] = coin
    
    result = {}
    current = amount
    while current > 0:
        coin = prev_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
    
    return dict(sorted(result.items()))

user_amount = int(input("Write your amount: >>> "))

print("\n" + "=" * 50)
print(f"РЕЗУЛЬТАТИ ДЛЯ СУМИ: {user_amount}")
print("=" * 50)

start = time.perf_counter()
res_greedy = find_coins_greedy(user_amount)
time_greedy = time.perf_counter() - start
print(f"Жадібний алгоритм: {res_greedy}")
print(f"Час виконання:      {time_greedy:.8f} секунд")
print("-" * 50)

start = time.perf_counter()
res_dp = find_min_coins(user_amount)
time_dp = time.perf_counter() - start
print(f"Динамічне прогр.:  {res_dp}")
print(f"Час виконання:      {time_dp:.8f} секунд")
print("=" * 50)