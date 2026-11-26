from database.dao import DAO
import networkx as nx

from model.bonifico import Bonifico


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        filiali = DAO.get_filiali()
        bonifici = DAO.get_bonifici()

        for filiali in filiali.values():
            self.G.add_nodes_from(filiali)

        collegamenti = {}
        for bonifico in bonifici:
            coppia = tuple(sorted((bonifico.id_filiale_origine, bonifico.id_filiale_destinazione)))
            importo = bonifico.importo
            if coppia not in collegamenti:
                num_collegamenti += 1
                collegamenti[coppia] = [importo, 1]
            else:
                collegamenti[coppia][0] += importo
                collegamenti[coppia][1] += 1

        # Ora itero sui collegamenti:
        # coppia contiene la tupla degli ID delle filiali
        # valori[0] contiene la somma degli importi
        # valori[1] contiene il numero di bonifici
        for coppia, valori in collegamenti.items():
            media = valori[0] / valori[1]
            if media >= threshold:
                self.G.add_edge(coppia[0], coppia[1], weight=media)









    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
