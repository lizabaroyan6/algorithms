def build_automaton(pattern, alphabet):
    m = len(pattern)
    delta = []
    for q in range(m + 1):
        row = {}
        for a in alphabet:
            k = min(m, q + 1)
            s = pattern[:q] + a
            while not s.endswith(pattern[:k]):
                k -= 1
            row[a] = k
        delta.append(row)
    return delta


def search(text, pattern, alphabet):
    delta = build_automaton(pattern, alphabet)
    m = len(pattern)
    q = 0
    result = []
    for i in range(len(text)):
        q = delta[q][text[i]]
        if q == m:
            result.append(i - m + 1)
    return result


print(search("abababacaba", "ababaca", "abc"))