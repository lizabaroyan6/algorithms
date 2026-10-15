
def egg_drop(eggs, floors):
    if floors == 0 or floors == 1:
        return floors

    if eggs == 1:
        return floors

    dp = [[0] * (floors + 1) for i in range(eggs + 1)]

    for e in range(1, eggs + 1):
        dp[e][1] = 1

    for f in range(1, floors + 1):
        dp[1][f] = f

    for e in range(2, eggs + 1):
        for f in range(2, floors + 1):
            dp[e][f] = float("inf")

            for x in range(1, f + 1):
                broken = dp[e - 1][x - 1]
                survived = dp[e][f - x]

                worst_case = 1 + max(broken, survived)

                dp[e][f] = min(dp[e][f], worst_case)

    return dp[eggs][floors]


print(egg_drop(2, 100))
