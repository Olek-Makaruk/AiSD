import time
import math
with open("lotr.txt", encoding='utf-8') as f:
    text = f.readlines()

S = ' '.join(text).lower()

# S idx - m
# W idx - i

def prereq(P, n):

    b = int(math.ceil(-n * math.log(P) / (math.log(2))**2))
    k = int(math.ceil(b/n * math.log(2)))
    PRIMES = [
        1000000007, 1000000009, 1000000021, 1000000033, 1000000087, 
        1000000093, 1000000097, 1000000103, 1000000123, 1000000181, 
        1000000207, 1000000223, 1000000241, 1000000271, 1000000289, 
        1000000297, 1000000321, 1000000349, 1000000363, 1000000403
    ]
    k_primes = PRIMES[:k]

    return b, k, k_primes

def hash(word, N, q):
    d = 256 
    # q = 101  # liczba pierwsza
    hw = 0
    for i in range(N):  # N - to długość wzorca
        hw = (hw*d + ord(word[i])) % q  # dla d będącego potęgą 2 można mnożenie zastąpić shiftem uzyskując pewne przyspieszenie obliczeń

    return hw

def bloom_filter(b, W_list, k_primes, N):
    table = [0 for _ in range(b)]
    for W in W_list:
        for prime in k_primes:
            idx = hash(W, N, prime) % b
            table[idx] = 1

    return table

def rabin_karp_bloom(W_list: list, S: str, k_primes: list, bloom: list):
    M = len(S)
    N = len(W_list[0])

    k = len(k_primes)
    b = len(bloom)

    found = []
    char_comps = 0
    collisions = 0

    d = 256

    # mnozniki

    h_array = []

    for q in k_primes:
        mult = pow(d, N - 1, q)
        h_array.append(mult)

    # krok zerowy (startowe hasze)

    hS_array = []
   
    for idx in range(k):
        hS = hash(S[0:N], N, k_primes[idx])
        hS_array.append(hS)

    passed_bloom = True

    # test czy przejdzie przez blooma
    for idx in range(k):
        bloom_idx = hS_array[idx] % b

        if not bloom[bloom_idx]:
            passed_bloom = False
            break
    
    if passed_bloom:
        found_match = False
        for W in W_list:
            match = True
            for i in range(N):
                char_comps += 1
                if S[i] != W[i]:
                    match = False
                    break
            if match:
                found.append(0)
                found_match = True
                break
        if not found_match:
            collisions += 1

    # glowna petla

    for m in range(1, M - N + 1):
        for idx in range(k):
            hS_array[idx] = (d * (hS_array[idx] - ord(S[m - 1]) * h_array[idx]) + ord(S[m + N - 1])) % k_primes[idx]

        passed_bloom = True

        for idx in range(k):
            bloom_idx = hS_array[idx] % b

            if not bloom[bloom_idx]:
                passed_bloom = False
                break
        
        if passed_bloom:
            found_match = False
            for W in W_list:
                match = True
                for i in range(N):
                    char_comps += 1
                    if S[m+i] != W[i]:
                        match = False
                        break
                if match:
                    found.append(m)
                    found_match = True
                    break
            if not found_match:
                collisions += 1

    return found, len(found), char_comps, collisions


def main():
    P = 0.001   # prawdopodobienstwo pomylki
    n = 20  # ilosc wzorcow

    W_list = ['gandalf', 'looking', 'blocked', 'comment', 'pouring',
                'finally', 'hundred', 'hobbits', 'however', 'popular',
                'nothing', 'enjoyed', 'stuffed', 'relaxed', 'himself',
                'present', 'deliver', 'welcome', 'baggins', 'further']
    N = len(W_list[0])

    t_start = time.perf_counter()

    b, k, k_primes = prereq(P, n)
    bloom_table = bloom_filter(b, [W_list[0]], k_primes, N)
    res, word_count, char_comp_count, collision_count = rabin_karp_bloom([W_list[0]], S, k_primes, bloom_table)

    t_stop = time.perf_counter()

    print("Dla 1 wzorca:")
    print(f"{word_count};{char_comp_count};{collision_count};{(t_stop - t_start):.7f}") 


    t_start = time.perf_counter()

    b, k, k_primes = prereq(P, n)
    bloom_table = bloom_filter(b, W_list, k_primes, N)
    res, word_count, char_comp_count, collision_count = rabin_karp_bloom(W_list, S, k_primes, bloom_table)

    t_stop = time.perf_counter()

    print("Dla 20 wzorców:")
    print(f"{word_count};{char_comp_count};{collision_count};{(t_stop - t_start):.7f}") 

    # czas nie wzrosl 20-krotnie, jest podobny w obu przypadkach

if __name__ == "__main__":
    main()