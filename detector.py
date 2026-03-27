import re

def find_promo_candidates(text: str):
    tokens = re.findall(r"\b[A-Z0-9\-]{10,}\b", text)
    promos = []

    for t in tokens:
        if (
            sum(c.isupper() for c in t) >= 4
            and any(c.isdigit() for c in t)
            and "-" in t
        ):
            promos.append(t)

    return promos
