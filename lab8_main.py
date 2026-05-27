import polska
from lab8_graph import Node, Matrix, Graph, GraphMatrix, GraphDict
from lab8_color import color_graph
# polska.draw_map(polska.graf)

def graf_test(graf):
    utworzone_wezly = {}

    for litera1, litera2 in polska.graf:
        
        if litera1 not in utworzone_wezly:
            wezel1 = Node(litera1, "")
            utworzone_wezly[litera1] = wezel1
            graf.insert_vertex(wezel1)
            
        if litera2 not in utworzone_wezly:
            wezel2 = Node(litera2, "")
            utworzone_wezly[litera2] = wezel2
            graf.insert_vertex(wezel2)

        graf.insert_edge(utworzone_wezly[litera1], utworzone_wezly[litera2], None)

    graf.delete_vertex(utworzone_wezly['K'])
    graf.delete_edge(utworzone_wezly['W'], utworzone_wezly['E'])

    polska.draw_map(graf)

if __name__ == "__main__":
    print("Testowanie reprezentacji: Lista Sąsiedztwa")
    graf_dict = GraphDict()
    graf_test(graf_dict)
    
    print("Testowanie reprezentacji: Macierz Sąsiedztwa")
    graf_matrix = GraphMatrix()
    graf_test(graf_matrix)

    # print(graf_matrix.neighbours(1))

    wynik_dfs = color_graph(graf_matrix, 'BFS')
    polska.draw_map(graf_matrix, wynik_dfs)