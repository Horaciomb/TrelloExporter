import requests
import time
import sys

class TrelloImporter:
    BASE_URL = "https://api.trello.com/1"

    def __init__(self, api_key: str, token: str, board_id: str):
        self.api_key = api_key
        self.token = token
        self.board_id = board_id
        self.auth = {"key": self.api_key, "token": self.token}

    def verify_connection(self) -> str:
        """Verify credentials and board accessibility. Returns board name."""
        if not self.api_key or not self.token or not self.board_id:
            raise ValueError("Las credenciales (API Key, Token) o el Board ID están vacíos.")

        url = f"{self.BASE_URL}/boards/{self.board_id}"
        r = requests.get(url, params=self.auth)
        if r.status_code != 200:
            raise ConnectionError(
                f"No se pudo acceder al tablero (Código {r.status_code}): {r.text}"
            )
        return r.json().get("name", "Sin nombre")

    def crear_lista(self, nombre: str) -> str:
        r = requests.post(
            f"{self.BASE_URL}/lists",
            params={**self.auth, "name": nombre, "idBoard": self.board_id}
        )
        r.raise_for_status()
        return r.json()["id"]

    def crear_tarjeta(self, nombre: str, id_lista: str) -> str:
        r = requests.post(
            f"{self.BASE_URL}/cards",
            params={**self.auth, "name": nombre, "idList": id_lista}
        )
        r.raise_for_status()
        return r.json()["id"]

    def crear_checklist(self, id_tarjeta: str, nombre: str = "Checklist") -> str:
        r = requests.post(
            f"{self.BASE_URL}/checklists",
            params={**self.auth, "idCard": id_tarjeta, "name": nombre}
        )
        r.raise_for_status()
        return r.json()["id"]

    def agregar_item_checklist(self, id_checklist: str, texto: str):
        r = requests.post(
            f"{self.BASE_URL}/checklists/{id_checklist}/checkItems",
            params={**self.auth, "name": texto}
        )
        r.raise_for_status()

    def importar_estructura(self, estructura: dict):
        """Imports list, cards, and checklists structure into the Trello Board."""
        for nombre_lista, tarjetas in estructura.items():
            print(f"\n📋 Creando lista: {nombre_lista}")
            id_lista = self.crear_lista(nombre_lista)
            time.sleep(0.3)  # Evita rate limiting de Trello

            if not isinstance(tarjetas, dict):
                continue

            for nombre_tarjeta, items in tarjetas.items():
                print(f"   🗂  Tarjeta: {nombre_tarjeta}")
                id_tarjeta = self.crear_tarjeta(nombre_tarjeta, id_lista)
                time.sleep(0.3)

                if items:
                    id_checklist = self.crear_checklist(id_tarjeta)
                    time.sleep(0.3)

                    for item in items:
                        print(f"      🔹 Checkitem: {item}")
                        self.agregar_item_checklist(id_checklist, item)
                        time.sleep(0.2)
