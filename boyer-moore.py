def boyer_moore_search(text, pattern):
    if not pattern:
        return 0

    m = len(pattern)
    n = len(text)

    bad_char = {}

    for i in range(m):
        bad_char[pattern[i]] = i

    s = 0

    while s <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        if j < 0:
            return s
        else:
            bad_index = bad_char.get(text[s + j], -1)
            s += max(1, j - bad_index)

    return -1


text = "ABAAABCD"
pattern = "ABCD"

print(boyer_moore_search(text, pattern))