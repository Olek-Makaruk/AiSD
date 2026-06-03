import time

def change_cost(P: str, T: str):
    """
    P - pattern
    T - text
    """
    i = len(P) - 1
    j = len(T) - 1

    if i == 0:
        return j   # pozostale znaki
    if j == 0:
        return i
    
    insert_cost = 1 + change_cost(P, T[:j])
    delete_cost = 1 + change_cost(P[:i], T)
    swap_cost = change_cost(P[:i], T[:j]) + (P[i] != T[j])

    return min(insert_cost, delete_cost, swap_cost)


def change_cost_pd(P: str, T: str):
    """
    P - pattern
    T - text
    """
    i = len(P) - 1
    j = len(T) - 1

    D = [[0 for _ in range(j+1)] for _ in range(i+1)]
    D[0] = [x for x in range(j+1)]
    for idx in range(i+1):
        D[idx][0] = idx

    parent = [['X' for _ in range(j+1)] for _ in range(i+1)]
    parent[0] = ['X'] + ['I'] * j
    for idx in range(1, i+1):
        parent[idx][0] = 'D'

    for x in range(i+1):
        for y in range(j+1):
            if x == 0 and y == 0:
                continue
            insert_cost = 1 + D[x][y-1]
            delete_cost = 1 + D[x-1][y]
            swap_cost = D[x-1][y-1] + (P[x]!=T[y])

            min_cost = min(insert_cost, delete_cost, swap_cost)
            D[x][y] = min_cost

            if min_cost == swap_cost:       # zmiana kolejnosci w if-else powoduje zmianę kolejności w ścieżce
                if P[x] != T[y]:
                    parent[x][y] = 'R'
                else:
                    parent[x][y] = 'M'
            elif min_cost == delete_cost:
                parent[x][y] = 'D'
            elif min_cost == insert_cost:
                parent[x][y] = 'I'

    # odtwarzanie sciezki
    path = []
    current = parent[-1][-1]
    x = i
    y = j
    while current != 'X':
        if x < 0 or y < 0:
            break
        path.append(current)
        if current == 'I':
            y -= 1
            current = parent[x][y]
        elif current == 'D':
            x -= 1
            current = parent[x][y]
        elif current == 'M' or current == 'R':
            x -= 1
            y -= 1
            current = parent[x][y]

    path.reverse()
    path = "".join(path)

    return D[-1][-1], path

def main():
    # P = ' kot'
    # T = ' koń'

    # t_start = time.perf_counter()
    # koszt = change_cost(P, T)
    # t_stop = time.perf_counter()

    # print(f"Koszt: {koszt}, czas obliczeń: {(t_stop - t_start):.7f}")

    # P =  ' kot'
    # T = ' pies'

    # t_start = time.perf_counter()
    # koszt = change_cost(P, T)
    # t_stop = time.perf_counter()

    # print(f"Koszt: {koszt}, czas obliczeń: {(t_stop - t_start):.7f}")

    # # pd

    # P = ' kot'
    # T = ' koń'

    P = ' thou shalt not'
    T = ' you should not'

    t_start = time.perf_counter()
    koszt, sciezka = change_cost_pd(P, T)
    t_stop = time.perf_counter()

    print(f"Koszt: {koszt}, sciezka: {sciezka} czas obliczeń: {(t_stop - t_start):.7f}")
    print(sciezka)
    print("DRMMMMMIRMRMMMM")

    x = [0, 1]
    y = x[-5]


    # P =  ' kot'
    # T = ' pies'

    # t_start = time.perf_counter()
    # koszt, sciezka = change_cost_pd(P, T)
    # t_stop = time.perf_counter()

    # print(f"Koszt: {koszt}, sciezka: {sciezka} czas obliczeń: {(t_stop - t_start):.7f}")




if __name__ == "__main__":
    main()
