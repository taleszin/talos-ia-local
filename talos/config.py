"""O que muda de um computador para outro. Tudo pode ser trocado por variável de ambiente."""
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Endereço padrão do Ollama.
OLLAMA = os.environ.get("TALOS_OLLAMA", "http://127.0.0.1:11434").rstrip("/")
MODELO = os.environ.get("TALOS_MODELO", "qwen2.5:3b")

# Verbetes em JSON. A amostra que vem junto é inventada.
VERBETES = Path(os.environ.get("TALOS_VERBETES", RAIZ / "dados" / "verbetes.json"))

# Cópia da Wikipédia em formato ZIM. Vazio: usa a amostra em JSON.
ZIM = os.environ.get("TALOS_ZIM", "")
