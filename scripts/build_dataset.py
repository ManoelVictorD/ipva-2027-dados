#!/usr/bin/env python3
"""Reconstrói o dataset inteiro (1 comando): python scripts/build_dataset.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ipva_2027_dados.build import build

if __name__ == "__main__":
    m = build()
    a = m["agregados"]
    print(
        f"OK: {a['ufs_confirmadas']} UFs confirmadas, "
        f"{a['ufs_a_verificar']} a verificar, "
        f"{a['linhas_calendario']} linhas de calendário"
    )
