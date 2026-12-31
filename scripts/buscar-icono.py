#!/usr/bin/env python3
"""Busca iconos en la colección local Material Symbols Outlined de esta skill.

Ejemplos:
  python scripts/buscar-icono.py settings
  python scripts/buscar-icono.py tema --cat "UI actions"
  python scripts/buscar-icono.py menu_open --svg
  python scripts/buscar-icono.py dark_mode --copy ./public/icons/
  python scripts/buscar-icono.py alarm --incluir-faltantes
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = SKILL_ROOT / "resources" / "icons" / "material-symbols-outlined"
INDEX_PATH = SKILL_ROOT / "resources" / "icons" / "material-symbols-outlined-index.json"


def load_index() -> dict:
    if not INDEX_PATH.exists():
        sys.exit(f"No se encontró el índice: {INDEX_PATH}")
    with INDEX_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def score_icon(item: dict, query: str) -> int:
    q = query.lower().strip()
    if not q:
        return 1
    name = item["name"].lower()
    if name == q:
        return 100
    if name.startswith(q):
        return 80
    if q in name:
        return 60
    tags = [t.lower() for t in item.get("tags", [])]
    if q in tags:
        return 50
    if any(q in t for t in tags):
        return 30
    if any(q in c.lower() for c in item.get("categories", [])):
        return 20
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Busca e inspecciona íconos locales Material Symbols Outlined (SVG 24px)."
    )
    parser.add_argument("query", nargs="?", default="", help="Texto, nombre o tag a buscar.")
    parser.add_argument("--cat", default="", help="Filtrar por categoría exacta (ej. 'UI actions', 'Text').")
    parser.add_argument("--limit", type=int, default=20, help="Máximo de resultados a mostrar (default: 20).")
    parser.add_argument("--svg", action="store_true", help="Imprimir el contenido SVG del ícono exacto (o primer resultado).")
    parser.add_argument("--copy", default="", help="Copiar el SVG del primer resultado a la carpeta indicada.")
    parser.add_argument("--incluir-faltantes", action="store_true", help="Buscar también en la lista de íconos legacy no incluidos en Material Symbols Outlined.")
    args = parser.parse_args()

    data = load_index()
    icons = data.get("icons", [])

    if args.cat:
        cat_l = args.cat.lower()
        icons = [i for i in icons if any(c.lower() == cat_l for c in i.get("categories", []))]

    scored = []
    for item in icons:
        s = score_icon(item, args.query)
        if s > 0:
            scored.append((s, item.get("popularity", 0), item))

    scored.sort(key=lambda x: (-x[0], -x[1], x[2]["name"]))

    if not scored:
        print(f"Sin coincidencias locales para '{args.query}'.")
    else:
        top = scored[: args.limit]
        print(f"Coincidencias en Material Symbols Outlined: {len(scored)} (mostrando {len(top)})\n")
        for _, _, item in top:
            cats = ", ".join(item.get("categories", []))
            svg_path = ICONS_DIR / f"{item['name']}.svg"
            exists = "OK" if svg_path.exists() else "FALTA_SVG"
            print(f"- {item['name']}  [{cats}]  ({exists})  -> {svg_path}")

        first = top[0][2]
        first_svg = ICONS_DIR / f"{first['name']}.svg"
        if args.svg and first_svg.exists():
            print(f"\n--- SVG: {first['name']} ---")
            print(first_svg.read_text(encoding="utf-8"))
        if args.copy and first_svg.exists():
            dest_dir = Path(args.copy)
            dest_dir.mkdir(parents=True, exist_ok=True)
            dest = dest_dir / first_svg.name
            shutil.copy2(first_svg, dest)
            print(f"\nCopiado a: {dest}")

    if args.incluir_faltantes or not scored:
        missing = data.get("unavailable_icons", [])
        m_hits = []
        for item in missing:
            s = score_icon(item, args.query)
            if s > 0:
                m_hits.append((s, item))
        m_hits.sort(key=lambda x: (-x[0], x[1]["name"]))
        if m_hits:
            print(f"\nÍconos legacy NO incluidos en Material Symbols Outlined ({len(m_hits)}):")
            for _, item in m_hits[: args.limit]:
                equiv = item.get("equivalent") or "sin equivalente automático"
                note = item.get("reason", "")
                print(f"- {item['name']}  -> equivalente sugerido: {equiv}  ({note})")


if __name__ == "__main__":
    main()
