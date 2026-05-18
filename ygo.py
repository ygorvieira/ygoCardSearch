#!/usr/bin/env python3

import sys
import requests
from urllib.parse import quote

API_URI = "https://db.ygoprodeck.com/api/v7/cardinfo.php?name={}"

def buscar_carta(nome_carta):
	uri = API_URI.format(quote(nome_carta))

	try:
		response = requests.get(uri, timeout=10)

		if response.status_code != 200:
			print(f"Erro HTTP: {response.status_code}")
			print(response.text)
			return

		data = response.json()

		if "data" not in data:
			print("Card não encontrado.")
			return

		carta = data["data"][0]

		print("=" * 50)
		print(f"Nome: {carta.get('name')}")
		print(f"Tipo de Card: {carta.get('type')}")
		print(f"Atributo: {carta.get('attribute')}")
		print(f"Tipo: {carta.get('race')}")
		print(f"ATK: {carta.get('atk')}")
		print(f"DEF: {carta.get('def')}")
		print(f"Nível: {carta.get('level')}")
		print(f"Texto: {carta.get('desc')}")
		print("=" * 50)

	except requests.RequestException as e:
		print(f"Erro de requisição: {e}")

def main():
	if len(sys.argv) < 2:
		print("Como usar:")
		print(f" python {sys.argv[0]} \"Nome do Card\"")
		sys.exit(1)

	nome_carta = " ".join(sys.argv[1:])
	buscar_carta(nome_carta)

if __name__ == "__main__":
	main()
	
