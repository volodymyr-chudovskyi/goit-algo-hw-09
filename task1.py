import timeit

def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount = amount % coin
    return result

def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    used_coins = [0] * (amount + 1)

    for s in range(1, amount + 1):
        for coin in coins:
            if s >= coin and dp[s - coin] + 1 < dp[s]:
                dp[s] = dp[s - coin] + 1
                used_coins[s] = coin
    
    result = {}
    curr = amount
    while curr > 0:
        coin = used_coins[curr]
        result[coin] = result.get(coin, 0) + 1
        curr -= coin
    return result

# Тест
if __name__ == '__main__':
    test_amounts = [100, 1000, 10000, 20000]

    print(f"{'Сума':<10} | {'Жадібний (сек)':<20} | {'Динамічне (сек)':<20}")
    print("-" * 55)

    for amount in test_amounts:
        greedy_time = timeit.timeit(lambda: find_coins_greedy(amount), number=10)
        dp_time = timeit.timeit(lambda: find_min_coins(amount), number=10)
        
        print(f"{amount:<10} | {greedy_time:<20.6f} | {dp_time:<20.6f}")