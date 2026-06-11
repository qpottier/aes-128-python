# Makefile pour l'implémentation AES-128

.PHONY: run test clean

# Lance l'algorithme complet
run:
	uv run python src/main.py


# Nettoie les fichiers de cache Python
clean:
	rm -rf src/__pycache__
	rm -rf .venv