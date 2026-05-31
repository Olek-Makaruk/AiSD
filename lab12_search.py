import time
with open("lotr.txt", encoding='utf-8') as f:
    text = f.readlines()

S = ' '.join(text).lower()

# S idx - m
# W idx - i

def search_naive(W: str, S: str):
    if not W:
        return [], 0
    if len(S) < len(W):
        return [], 0
    
    found = []
    counter = 0
    for m in range(len(S) - len(W) + 1):
        match = True
        for i in range(len(W)):
            counter += 1
            if S[m + i] != W[i]:
                match = False
                break

        if match:
            found.append(m)

    return found, counter

def rabin_karp(W: str, S: str):
    M = len(S)
    N = len(W)

    hW = hash(W, N)

    found = []
    char_comps = 0
    collisions = 0
    for m in range(M - N + 1):
        hS = hash(S[m:m+N], N)
        if hS == hW:

            match = True
            for i in range(N):
                char_comps += 1
                if S[m+i] != W[i]:
                    match = False
                    break

            if match:
                found.append(m)
            else:
                collisions += 1

    return found, len(found), char_comps, collisions

def hash(word, N):
    d = 256 
    q = 101  # liczba pierwsza
    hw = 0
    for i in range(N):  # N - to długość wzorca
        hw = (hw*d + ord(word[i])) % q  # dla d będącego potęgą 2 można mnożenie zastąpić shiftem uzyskując pewne przyspieszenie obliczeń

    return hw

def rabin_karp_rh(W: str, S: str):
    M = len(S)
    N = len(W)

    hW = hash(W, N)

    found = []
    char_comps = 0
    collisions = 0

    h = 1
    for _ in range(N-1):  # N - jak wyżej - długość wzorca
        h = (h*d) % q  

    m = 0
    hS = hash(S[m:m+N], N)
    if hS == hW:
        match = True
        for i in range(N):
            char_comps += 1
            if S[m+i] != W[i]:
                match = False
                break
        if match:
            found.append(m)
        else:
            collisions += 1

    for m in range(1, M - N + 1):
        hS = (d * (hS - ord(S[m - 1]) * h) + ord(S[m + N - 1])) % q
        if hS == hW:
            match = True
            for i in range(N):
                char_comps += 1
                if S[m+i] != W[i]:
                    match = False
                    break

            if match:
                found.append(m)
            else:
                collisions += 1

    return found, len(found), char_comps, collisions


def main():
    wzorzec = "time."

    # print("Naiwny:")
    t_start = time.perf_counter()
    res, counter = search_naive(wzorzec, S)
    t_stop = time.perf_counter()
    print(f"{len(res)};{counter};{(t_stop - t_start):.7f}")

    global d, q
    d = 256
    q = 101
    
    # print("RabinKarp:")
    t_start = time.perf_counter()
    res, word_count, char_comp_count, collision_count = rabin_karp(wzorzec, S)
    t_stop = time.perf_counter()
    print(f"{word_count};{char_comp_count};{collision_count};{(t_stop - t_start):.7f}") 

    # print("RabinKarp z rolling hash:")
    t_start = time.perf_counter()
    res, word_count, char_comp_count, collision_count = rabin_karp_rh(wzorzec, S)
    t_stop = time.perf_counter()
    print(f"{word_count};{char_comp_count};{collision_count};{(t_stop - t_start):.7f}") 

if __name__ == "__main__":
    main()