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
            if S[m + i] != W[i]:
                match = False
                counter += 1
                break

        if match:
            found.append(m)

    return found, counter

def rabin_karp(W: str, S: str):
    M = len(S)
    N = len(W)

    hW = hash(W, N)

    found = []
    counter = 0
    for m in range(M - N + 1):
        hS = hash(S[m:m+N], N)
        if hS == hW:
            counter += 1
            if S[m:m+N] == W:
                found.append(m)
    return found, counter

def hash(word, N):
    d = 256 
    q = 101  # liczba pierwsza
    hw = 0
    for i in range(N):  # N - to długość wzorca
        hw = (hw*d + ord(word[i])) % q  # dla d będącego potęgą 2 można mnożenie zastąpić shiftem uzyskując pewne przyspieszenie obliczeń

    return hw


def main():
    print("Naiwny:")
    t_start = time.perf_counter()
    res = search_naive("this", S)
    print(f"{res}, len:{len(res[0])}")
    t_stop = time.perf_counter()
    print("Czas obliczeń:", "{:.7f}".format(t_stop - t_start)) 
    
    print("RabinKarp:")
    t_start = time.perf_counter()
    res = rabin_karp("this", S)
    print(f"{res}, len:{len(res[0])}")
    t_stop = time.perf_counter()
    print("Czas obliczeń:", "{:.7f}".format(t_stop - t_start)) 

if __name__ == "__main__":
    main()