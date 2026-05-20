from trie import Trie
from graphs import GraphAdjList, GraphAdjMatrix


def run_tests():
    print("=" * 60)
    print(" TP2 - TESTES E VALIDAÇÕES (ORDEM COMPLETA)")
    print("=" * 60)

    # EXERCÍCIO 1: Implementação da Trie (Inserção)
    print("\n[Exercício 1] Inserção na Trie")
    trie = Trie()
    palavras = ["car", "cart", "carro", "cat", "dog", "dogma"]
    for p in palavras:
        trie.insert(p)
        print(f" - Inserido: '{p}'")

    trie.insert("c")
    print(" - Inserido: 'c' (palavra que é prefixo de outra)")

    # EXERCÍCIO 2: Busca Exata (search)
    print("\n[Exercício 2] Busca Exata em Trie")
    print(f" -> Palavra existente ('carro'): {trie.search('carro')}")
    print(f" -> Inexistente c/ prefixo ('xyz'): {trie.search('xyz')}")
    print(f" -> Prefixo que não é palavra ('ca'): {trie.search('ca')}")
    print(f" -> Palavra vazia (''): {trie.search('')}")

    # EXERCÍCIO 3: Busca por prefixo (starts_with)
    print("\n[Exercício 3] Busca por Prefixo (5 testes obrigatórios)")
    print(f" 1. Prefixo que é palavra ('car'): {trie.starts_with('car')}")
    print(f" 2. Prefixo existente não-palavra ('ca'): {trie.starts_with('ca')}")
    print(f" 3. Prefixo existente ('do'): {trie.starts_with('do')}")
    print(f" 4. Prefixo existente ('dogm'): {trie.starts_with('dogm')}")
    print(f" 5. Prefixo inexistente ('z'): {trie.starts_with('z')}")

    # EXERCÍCIO 4: Traversal (_collect_words)
    print("\n[Exercício 4] Enumerar palavras (Traversal)")
    todas_palavras = trie._collect_words(trie.root, "")
    print(f" -> Todas as palavras a partir da raiz:\n    {todas_palavras}")

    palavras_c = trie._collect_words(trie._get_node("c"), "c")
    print(f" -> Palavras a partir do prefixo 'c':\n    {palavras_c}")

    # EXERCÍCIO 5: Autocomplete
    print("\n[Exercício 5] Autocomplete")
    print(
        f" -> Prefixo com mais de k palavras ('car', k=2): {trie.autocomplete('car', k=2)}"
    )
    print(
        f" -> Prefixo com menos de k palavras ('dog', k=5): {trie.autocomplete('dog', k=5)}"
    )
    print(f" -> Prefixo inexistente ('xyz', k=3): {trie.autocomplete('xyz', k=3)}")

    # EXERCÍCIO 6: Autocorrect
    print("\n[Exercício 6] Autocorrect (6 casos)")
    print(f" 1. Correta existente ('cart'): {trie.autocorrect('cart')}")
    print(f" 2. Erro no final ('carrx'): {trie.autocorrect('carrx')}")
    print(
        f" 3. Erro no meio ('cxrro'): {trie.autocorrect('cxrro')} (Desempata c/ a menor lex)"
    )
    print(f" 4. Prefixo comum pequeno ('dogmatic'): {trie.autocorrect('dogmatic')}")
    print(f" 5. Fora do vocabulário ('zebra'): {trie.autocorrect('zebra')}")
    print(
        f" 6. Empate de prefixo ('ca'): {trie.autocorrect('ca')} (Retorna 1ª lexicograficamente)"
    )

    # EXERCÍCIOS 7, 8 e 10: Grafos e Exportação Mermaid
    print("\n" + "=" * 60)
    print(" GRAFOS E INTEGRAÇÃO")
    print("=" * 60)

    print("\n[Exercícios 7 e 8] Lista e Matriz de Adjacência")
    g_list = GraphAdjList()
    g_mat = GraphAdjMatrix()

    # Grafo de teste: 10 vértices e 12 arestas
    arestas = [
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("B", "E"),
        ("C", "F"),
        ("C", "G"),
        ("D", "H"),
        ("E", "H"),
        ("F", "I"),
        ("G", "I"),
        ("H", "J"),
        ("I", "J"),
    ]

    for u, v in arestas:
        g_list.add_edge(u, v, directed=False)
        g_mat.add_edge(u, v, directed=False)

    print(" -> Grafo criado com 10 vértices e 12 arestas.")
    print(f" -> Consistência Matriz (has_edge A-B): {g_mat.has_edge('A', 'B')}")
    print(f" -> Consistência Lista (has_edge A-B): {g_list.has_edge('A', 'B')}")

    print("\n[Exercício 10] Exportação do grafo em Mermaid (Lista de Adjacência)")
    print(g_list.to_mermaid(directed=False))

    # EXERCÍCIO 11: Integração Trie + Grafo
    print("\n[Exercício 11] Integração: Trie como Índice de Vértices")
    t_idx = Trie()
    g_idx = GraphAdjList()

    # Criando conjunto de vértices com nomes textuais
    entidades = ["user_alice", "user_bob", "user_charlie", "service_auth", "service_db"]

    for e in entidades:
        t_idx.insert(e)
        g_idx.add_vertex(e)

    # Criando conexão apenas entre alice e auth
    g_idx.add_edge("user_alice", "service_auth", directed=True)

    # Função integradora
    def find_vertices_by_prefix(grafo, indice_trie, prefix, k):
        candidatos = indice_trie.autocomplete(prefix, k)
        return [c for c in candidatos if c in grafo.adj]

    # 3 Consultas por prefixo
    print(
        f" -> Busca 1 ('user_', k=5): {find_vertices_by_prefix(g_idx, t_idx, 'user_', 5)}"
    )
    print(
        f" -> Busca 2 ('service', k=1): {find_vertices_by_prefix(g_idx, t_idx, 'service', 1)}"
    )
    print(
        f" -> Busca 3 ('admin', k=5): {find_vertices_by_prefix(g_idx, t_idx, 'admin', 5)}"
    )

    print("\n" + "=" * 60)
    print(" FIM DA EXECUÇÃO")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
