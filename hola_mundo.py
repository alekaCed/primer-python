#!/usr/bin/env python3
from typing import Tuple


def count_name_stats(name: str) -> Tuple[int, int, int]:
	"""Devuelve (total_chars, vowels, consonants) para `name`.
	Sólo cuenta letras como vocales o consonantes; ignora espacios y otros símbolos.
	"""
	vowels_set = set("aeiouáéíóúAEIOUÁÉÍÓÚ")
	total = 0
	vowels = 0
	consonants = 0
	for ch in name:
		if ch.isalpha():
			total += 1
			if ch in vowels_set:
				vowels += 1
			else:
				consonants += 1
	return total, vowels, consonants


def main() -> None:
	print("Hola mundo")
	try:
		name = input("Ingresa tu nombre y presiona Enter: ").strip()
	except EOFError:
		print("No se recibió entrada. Saliendo.")
		return

	total, vowels, consonants = count_name_stats(name)

	print(f"Tu nombre: {name}")
	print(f"Número de caracteres (letras): {total}")
	print(f"Vocales: {vowels}")
	print(f"Consonantes: {consonants}")


if __name__ == "__main__":
	main()
