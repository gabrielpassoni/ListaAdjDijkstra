import math

INFINITO = float('inf')


def criar_grafo():
    while True:
        print("\n--- CONFIGURAÇÃO DO GRAFO ---")
        print("[1] GRAFO NÃO DIRECIONADO")
        print("[2] GRAFO DIRECIONADO")
        opcao = input("Escolha o tipo de grafo: ").strip()

        if opcao == '1':
            direcionado = False
            print("\n✅ GRAFO NÃO DIRECIONADO CRIADO COM SUCESSO!!")
            return {}, direcionado
        elif opcao == '2':
            direcionado = True
            print("\n✅ GRAFO DIRECIONADO CRIADO COM SUCESSO!!")
            return {}, direcionado
        else:
            print("\n❌ Opção inválida! Escolha 1 para Não Direcionado ou 2 para Direcionado.")


def inserir_vertice(grafo, vertice):
    if not vertice:
        print("❌ Erro: o nome do vértice não pode ser vazio.")
        return
    if vertice not in grafo:
        grafo[vertice] = []
        print(f"Vertice '{vertice}' foi inserido.")
    else:
        print(f"O vertice '{vertice}' ja existe.")


def _definir_peso(lista, destino, peso):
    for i, (v, _) in enumerate(lista):
        if v == destino:
            lista[i] = (destino, peso)
            return
    lista.append((destino, peso))


def inserir_aresta(grafo, origem, destino, peso=1, nao_direcionado=False):
    if origem not in grafo or destino not in grafo:
        print(f"❌ Erro: Não é possível inserir a aresta. O(s) vértice(s) '{origem}' e/ou '{destino}' não existem.")
        return

    if peso < 0:
        print("❌ Erro: o algoritmo de Dijkstra não aceita pesos negativos.")
        return

    _definir_peso(grafo[origem], destino, peso)

    if nao_direcionado:
        _definir_peso(grafo[destino], origem, peso)
    print(f"Aresta entre '{origem}' e '{destino}' (peso {peso}) foi adicionada!")


def vizinhos(grafo, vertice):
    if vertice in grafo:
        return grafo[vertice]
    return []


def listar_vizinhos(grafo, vertice):
    if vertice in grafo:
        lista = vizinhos(grafo, vertice)
        texto = ", ".join(f"{v} (peso {p})" for v, p in lista) or "nenhum"
        print(f"Vizinhos do vertice '{vertice}': {texto}")
        return lista
    else:
        print(f"O vertice '{vertice}' nao existe.")
        return []


def exibir_grafo(grafo):
    if not grafo:
        print("O GRAFO ESTÁ VAZIO!!.")
        return
    for v in grafo:
        texto = ", ".join(f"{d}({p})" for d, p in vizinhos(grafo, v))
        print(f"Vertice {v} --> [{texto}]")


def peso_aresta(grafo, origem, destino):
    for v, p in vizinhos(grafo, origem):
        if v == destino:
            return p
    return None


def existe_aresta(grafo, origem, destino):
    return peso_aresta(grafo, origem, destino) is not None


def remover_aresta(grafo, origem, destino, nao_direcionado=False):
    removido = False
    if existe_aresta(grafo, origem, destino):
        grafo[origem] = [(v, p) for v, p in grafo[origem] if v != destino]
        removido = True

    if nao_direcionado and existe_aresta(grafo, destino, origem):
        grafo[destino] = [(v, p) for v, p in grafo[destino] if v != origem]
        removido = True

    if removido:
        print(f"A aresta entre '{origem}' e '{destino}' foi removida!")
    else:
        print(f"A aresta entre '{origem}' e '{destino}' não existe.")


def remover_vertice(grafo, vertice):
    if vertice in grafo:
        for outro in grafo:
            grafo[outro] = [(v, p) for v, p in grafo[outro] if v != vertice]
        del grafo[vertice]
        print(f"Vertice '{vertice}' foi removido.")
    else:
        print(f"O vertice '{vertice}' nao existe no grafo.")


def grau_vertices(grafo, eh_direcionado):
    graus = {}
    for v in grafo:
        graus[v] = {'out': len(grafo[v]), 'in': 0, 'total': 0}

    for u in grafo:
        for v, _ in grafo[u]:
            if v in graus:
                graus[v]['in'] += 1

    for v in graus:
        if eh_direcionado:
            graus[v]['total'] = graus[v]['out'] + graus[v]['in']
        else:
            graus[v]['total'] = graus[v]['out']
            
    return graus


def percurso_valido(grafo, caminho):
    if len(caminho) < 2:
        print(f"O percurso {caminho} é válido (trivial).")
        return True

    custo = 0
    for i in range(len(caminho) - 1):
        origem = caminho[i]
        destino = caminho[i + 1]
        peso = peso_aresta(grafo, origem, destino)
        if peso is None:
            print(f"O percurso {caminho} não é possível (falha com os vértices '{origem}' e '{destino}').")
            return False
        custo += peso

    print(f"O percurso {caminho} é possível. Custo total: {custo}")
    return True


# ===================== DIJKSTRA =====================

def dijkstra(grafo, inicio, destino):
    processados = []
    distancia = {v: INFINITO for v in grafo}
    anterior = {v: None for v in grafo}
    distancia[inicio] = 0

    while len(processados) < len(grafo):
        atual = None
        for v in grafo:
            if v not in processados and (atual is None or distancia[v] < distancia[atual]):
                atual = v

        if distancia[atual] == INFINITO:
            break

        if atual == destino:
            break

        processados.append(atual)
        lista_vizinhos = vizinhos(grafo, atual)

        for vizinho, peso in lista_vizinhos:
            nova_distancia = distancia[atual] + peso
            if nova_distancia < distancia[vizinho]:
                distancia[vizinho] = nova_distancia
                anterior[vizinho] = atual

    return montar_caminho(anterior, distancia, inicio, destino)


def montar_caminho(anterior, distancia, inicio, destino):
    if distancia[destino] == INFINITO:
        return [], INFINITO

    caminho = []
    atual = destino
    while atual is not None:
        caminho.insert(0, atual)
        atual = anterior[atual]

    return caminho, distancia[destino]


def menor_caminho(grafo, inicio, destino):
    if inicio not in grafo or destino not in grafo:
        print(f"❌ Erro: o(s) vértice(s) '{inicio}' e/ou '{destino}' não existem.")
        return

    caminho, dist = dijkstra(grafo, inicio, destino)

    if not caminho:
        print(f"Não existe caminho de '{inicio}' até '{destino}'.")
    else:
        print(f"Menor caminho de '{inicio}' até '{destino}': {' -> '.join(caminho)}")
        print(f"Distância total: {dist}")


def distancias_a_partir_de(grafo, inicio):
    if inicio not in grafo:
        print(f"❌ Erro: o vértice '{inicio}' não existe.")
        return

    print(f"\n--- DIJKSTRA A PARTIR DE '{inicio}' ---")
    for v in grafo:
        caminho, dist = dijkstra(grafo, inicio, v)
        if not caminho:
            print(f"'{v}': inalcançável")
        else:
            print(f"'{v}': distância {dist} | caminho {' -> '.join(caminho)}")


def carregar_exemplo(grafo, nao_direcionado):
    grafo.clear()
    for v in ["A", "B", "C", "D", "E", "F"]:
        inserir_vertice(grafo, v)
    arestas = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5),
               ("C", "D", 8), ("C", "E", 10), ("D", "E", 2), ("D", "F", 6),
               ("E", "F", 2)]
    for u, v, p in arestas:
        inserir_aresta(grafo, u, v, p, nao_direcionado)


def ler_peso():
    while True:
        texto = input("Insira o PESO da aresta: ").strip().replace(",", ".")
        try:
            peso = float(texto)
        except ValueError:
            print("Peso inválido. Digite um número.")
            continue
        if math.isnan(peso) or math.isinf(peso):
            print("Peso inválido. Digite um número finito.")
            continue
        return int(peso) if peso.is_integer() else peso


def main():
    grafo, eh_direcionado = criar_grafo()

    while True:
        print("""
        -=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
        [1]  - Inserir Vertice
        [2]  - Inserir Aresta (com peso)
        [3]  - Remover Vertice
        [4]  - Remover Aresta
        [5]  - Calcular Grau
        [6]  - Verificar Aresta
        [7]  - Verificar Vizinhos
        [8]  - Verificar Percurso
        [9]  - Exibir Grafo
        [10] - Menor Caminho (Dijkstra)
        [11] - Carregar Grafo de Exemplo
        [12] - Distâncias a partir de uma Origem (Dijkstra)
        [0]  - Sair
        -=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
        """)

        try:
            op = int(input("Escolha: ").strip())
        except ValueError:
            print("Opcao invalida. Por favor, insira um numero inteiro.")
            continue

        match op:
            case 0:
                print("SAINDO...")
                break
            case 1:
                v = input("Insira um VERTICE: ").strip()
                inserir_vertice(grafo, v)
            case 2:
                u = input("Insira o 1º VERTICE da aresta: ").strip()
                v = input("Insira o 2º VERTICE da aresta: ").strip()
                peso = ler_peso()
                inserir_aresta(grafo, u, v, peso, nao_direcionado=not eh_direcionado)
            case 3:
                v = input("Digite o nome do vertice para ser removido: ").strip()
                remover_vertice(grafo, v)
            case 4:
                u = input("Insira o 1° vertice da aresta a remover: ").strip()
                v = input("Insira o 2° vertice da aresta a remover: ").strip()
                remover_aresta(grafo, u, v, nao_direcionado=not eh_direcionado)
            case 5:
                graus = grau_vertices(grafo, eh_direcionado)
                print("\n--- GRAU DOS VÉRTICES ---")
                for v, g in graus.items():
                    print(f"Vértice '{v}' -> Entrada: {g['in']} | Saída: {g['out']} | Total: {g['total']}")
            case 6:
                u = input("Digite o 1° vertice: ").strip()
                v = input("Digite o 2° vertice: ").strip()
                peso = peso_aresta(grafo, u, v)
                if peso is not None:
                    print(f"A aresta em questão EXISTE! (peso {peso})")
                else:
                    print("A aresta em questão NÃO EXISTE!")
            case 7:
                u = input("Digite o vertice para listar os vizinhos: ").strip()
                listar_vizinhos(grafo, u)
            case 8:
                entrada = input("Digite o percurso, separado por virgulas (A,B,C etc): ").strip()
                percurso = [x.strip() for x in entrada.split(",")]
                percurso_valido(grafo, percurso)
            case 9:
                exibir_grafo(grafo)
            case 10:
                u = input("Digite o vertice de ORIGEM: ").strip()
                v = input("Digite o vertice de DESTINO: ").strip()
                menor_caminho(grafo, u, v)
            case 11:
                carregar_exemplo(grafo, nao_direcionado=not eh_direcionado)
                print("\nGrafo de exemplo carregado:")
                exibir_grafo(grafo)
            case 12:
                u = input("Digite o vertice de ORIGEM: ").strip()
                distancias_a_partir_de(grafo, u)
            case _:
                print("OPÇÃO INCORRETA. TENTE NOVAMENTE!!")


if __name__ == "__main__":
    main()