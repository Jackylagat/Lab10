import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        try:
            treshold = float(self._view.importo_medio_minimo.value)
            self._model.costruisci_grafo(treshold)
            num_nodi = self._model.get_num_nodes()
            num_archi = self._model.get_num_edges()
            archi = self._model.get_all_edges()

        except ValueError:
            self._view.show_alert('Inserire un importo valido')
            return


        self._view.lista_visualizzazione.controls.clear()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {num_nodi}"))

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {num_archi}"))




        for i, (id1, id2, peso) in enumerate(archi, start=1):
            f1 = self._model.get_filiale(id1)
            f2 = self._model.get_filiale(id2)
            self._view.lista_visualizzazione.controls.append(ft.Text(
                f"{i}) [{f1.nome} ({f1.provincia}) -> {f2.nome} ({f2.provincia})] -- "
                f"Importo medio per bonifico: € {peso['weight']:.2f}"
            ))
        self._view.update()






