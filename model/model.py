import networkx as nx
from database.dao import DAO
from collections import deque
from time import time



class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        #1) pulisco il grafo da eventuali esecuzioni precedenti
        self.G.clear()
        self._id_map =  {}

        #2) Carico tutte le stazioni in una mappa {id: oggetto Stazione}
        stazioni = DAO.get_all_stazioni()
        for s in stazioni:
            self._id_map[s.id] = s

        # 3) Carico le tratte fino all'anno indicato e aggiungo gli archi
        # add_edge() inserisce automaticamente nel grafo SOLO le stazioni coinvolte
        tratte = DAO.get_tratte_fino_ad_anno(year)
        for t in tratte:
            u = self._id_map[t.id_stazione1]
            v = self._id_map[t.id_stazione2]
            self.G.add_edge(u, v)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable_bfs_tree(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        #metodo 1: metodo NetworkX bfs_tree()
        tree = nx.bfs_tree(self.G, start)
        nodi = list(tree.nodes())
        nodi.remove(start)
        return nodi

    def get_reachable_recursive(self, start):
        """Tecnica 2: algoritmo ricorsivo DFS."""
        visitati = set()
        self._dfs_ricorsiva(start, visitati)
        visitati.remove(start)
        return list(visitati)

    def _dfs_ricorsiva(self, nodo, visitati):
        visitati.add(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._dfs_ricorsiva(vicino, visitati)

    def get_reachable_iterative(self, start):
        """Tecnica 3: algoritmo iterativo (BFS) con visitati e da_visitare (deque)."""
        visitati = []
        da_visitare = deque()

        da_visitare.append(start)
        visitati.append(start)

        while len(da_visitare) > 0:
            nodo_corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(nodo_corrente):
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        visitati.remove(start)
        return visitati

    def get_reachable(self, start):
        """
        Esegue e confronta le tecniche di ricerca dei nodi raggiungibili da `start`,
        restituendo l'elenco (senza `start`).
        """
        t0 = time()
        a = self.get_reachable_bfs_tree(start)
        t1 = time()

        b = self.get_reachable_recursive(start)
        t2 = time()

        c = self.get_reachable_iterative(start)
        t3 = time()

        print(f"[BFS NetworkX] {len(a)} nodi in {(t1 - t0):.6f} s")
        print(f"[DFS Ricorsiva] {len(b)} nodi in {(t2 - t1):.6f} s")
        print(f"[Iterativa]     {len(c)} nodi in {(t3 - t2):.6f} s")

        return a
