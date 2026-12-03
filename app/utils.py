import re
import unicodedata


def slugify(texto):
    """Transforma um título em slug para URL: "Olá, Mundo!" -> "ola-mundo"."""
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    texto = re.sub(r"[^a-zA-Z0-9]+", "-", texto).strip("-").lower()
    return texto[:200] or "item"
