def knapsack_01(W, wt, val, n):
    dp = [[0 for x in range(W+1)] for x in range(n + 1)]
    for i in range(n + 1):
        for w in range(W + 1):    
                if i == 0 and w == 0:
                    dp[i][w] = 0
                elif wt[i-1] <= w:                
                    dp[i][w] = max(val[i - 1] + dp[i - 1][w - wt[i - 1]], dp[i-1][w])
                else:                
                    dp[i][w] = dp[i - 1][w]

    return dp[n][w]

# Пример использования
wt = [1, 3, 5, 6, 7]  # Веса предметов
val = [1, 8, 18, 22, 28]  # Их ценности
W = 11  # Вместимость рюкзака
n = len(val)

result = knapsack_01(W, wt, val, n)
print(result)  # Вывод: 40 (берём предметы весом 5 и 6 кг)

