def lcs_length(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)    
    dp = [[0] * (n + 1) for _ in range(m + 1)] # Создаём таблицу DP размером (m+1) x (n+1), заполненную нулями    
    for i in range(1, m + 1): # Заполняем таблицу
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:                
                dp[i][j] = dp[i - 1][j - 1] + 1 # Символы совпадают: увеличиваем длину LCS на 1
            else:                
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]) # Символы не совпадают: берём максимум из двух вариантов
        print(dp[i][j])

    return dp[m][n]


# Пример использования
if __name__ == "__main__":
    str1 = "ABCBDAB"
    str2 = "BDCABA"
    print(f"Длина LCS: {lcs_length(str1, str2)}")  # (одна из LCS — "BCBA" или "BDAB")
