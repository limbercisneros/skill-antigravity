#!/usr/bin/env python3
"""Valida la integridad estructural y documental de antigravity-ui-design-system.

Comprueba:
  1. Existencia de archivos principales.
  2. Frontmatter YAML básico en SKILL.md (name y description).
  3. Enlaces relativos válidos en archivos Markdown.
  4. Fuente única de `:root` en references/01-fundamentos/colores-temas.md.
  5. Límite de líneas (<= 500) en guías y documentos principales.
  6. Sintaxis Python de los scripts en scripts/.
  7. Consistencia del índice JSON de íconos frente a los SVG locales.

Uso:
  python3 scripts/validar-skill.py
  python3 scripts/validar-skill.py --quiet
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = (
    "SKILL.md",
    "README.md",
    "CONTRIBUTING.md",
    "AGENTS.md",
    "LICENSE",
    "references/guia-de-edicion.md",
    "references/01-fundamentos/colores-temas.md",
    "scripts/buscar-icono.py",
    "resources/icons/material-symbols-outlined-index.json",
    "resources/icons/catalogo/README.md",
)

SINGLE_SOURCE_CSS = Path("references/01-fundamentos/colores-temas.md")
PRINT_OVERRIDE_CSS = Path("references/07-calidad-normas/impresion-exportacion.md")
MAX_DOC_LINES = 500

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
ROOT_DECL_RE = re.compile(r":root\s*\{")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def iter_non_code_lines(text: str):
    """Itera (número_línea, línea) omitiendo bloques de código cercados."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    for idx, line in enumerate(text.splitlines(), 1):
        m = FENCE_RE.match(line)
        if m:
            marker = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            yield idx, line


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Falta el archivo requerido: {rel}")


def check_skill_frontmatter(errors: list[str]) -> None:
    skill_path = ROOT / "SKILL.md"
    if not skill_path.is_file():
        return
    text = skill_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append("SKILL.md debe comenzar con frontmatter YAML ('---').")
        return
    try:
        end_idx = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        errors.append("SKILL.md: el frontmatter YAML no tiene cierre ('---').")
        return
    frontmatter = "\n".join(lines[1:end_idx])
    for key in ("name", "description"):
        if not re.search(rf"^{key}\s*:\s*\S+", frontmatter, re.MULTILINE):
            errors.append(f"SKILL.md: falta el campo obligatorio '{key}' en frontmatter.")


def collect_markdown_files() -> tuple[list[Path], list[Path]]:
    """Devuelve (docs_principales, todos_los_md_con_catalogo)."""
    main_docs: list[Path] = []
    for name in ("SKILL.md", "README.md", "CONTRIBUTING.md", "AGENTS.md"):
        p = ROOT / name
        if p.is_file():
            main_docs.append(p)
    pr_tpl = ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md"
    if pr_tpl.is_file():
        main_docs.append(pr_tpl)
    refs_dir = ROOT / "references"
    if refs_dir.is_dir():
        main_docs.extend(sorted(refs_dir.rglob("*.md")))

    all_docs = list(main_docs)
    cat_dir = ROOT / "resources" / "icons" / "catalogo"
    if cat_dir.is_dir():
        all_docs.extend(sorted(cat_dir.rglob("*.md")))
    return main_docs, all_docs


def check_links(docs: list[Path], errors: list[str]) -> None:
    for doc in docs:
        rel_doc = doc.relative_to(ROOT)
        text = doc.read_text(encoding="utf-8")
        for line_no, line in iter_non_code_lines(text):
            cleaned = INLINE_CODE_RE.sub("", line)
            for match in LINK_RE.finditer(cleaned):
                raw_target = match.group(1).strip()
                if not raw_target:
                    continue
                target = raw_target.split()[0].strip("<>")
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                resolved = (doc.parent / path_part).resolve()
                if not resolved.exists():
                    errors.append(f"{rel_doc}:{line_no}: enlace relativo roto -> {target}")


def check_single_root_source(errors: list[str]) -> None:
    refs_dir = ROOT / "references"
    if not refs_dir.is_dir():
        return
    for doc in sorted(refs_dir.rglob("*.md")):
        rel = doc.relative_to(ROOT)
        if rel in (SINGLE_SOURCE_CSS, PRINT_OVERRIDE_CSS):
            continue
        text = doc.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), 1):
            if ROOT_DECL_RE.search(line):
                errors.append(
                    f"{rel}:{line_no}: no redefinas `:root {{` fuera de {SINGLE_SOURCE_CSS}"
                )


def check_line_limits(main_docs: list[Path], errors: list[str]) -> None:
    for doc in main_docs:
        count = len(doc.read_text(encoding="utf-8").splitlines())
        if count > MAX_DOC_LINES:
            rel = doc.relative_to(ROOT)
            errors.append(
                f"{rel}: tiene {count} líneas (máximo recomendado: {MAX_DOC_LINES})."
            )


def check_python_scripts(errors: list[str]) -> None:
    scripts_dir = ROOT / "scripts"
    if not scripts_dir.is_dir():
        return
    for script in sorted(scripts_dir.glob("*.py")):
        rel = script.relative_to(ROOT)
        try:
            source = script.read_text(encoding="utf-8")
            ast.parse(source, filename=str(rel))
        except SyntaxError as exc:
            errors.append(f"{rel}:{exc.lineno}: error de sintaxis Python -> {exc.msg}")


def check_icon_index(errors: list[str]) -> None:
    index_path = ROOT / "resources" / "icons" / "material-symbols-outlined-index.json"
    if not index_path.is_file():
        return
    try:
        data = json.loads(index_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"Índice de íconos inválido (JSON): {exc}")
        return

    for key in ("counts", "icons", "legacy_extra_icons"):
        if key not in data:
            errors.append(f"Índice de íconos: falta la clave '{key}'.")
            return

    canonical_dir = ROOT / "resources" / "icons" / "material-symbols-outlined"
    legacy_dir = ROOT / "resources" / "icons" / "legacy-extra"
    canonical_svgs = len(list(canonical_dir.glob("*.svg"))) if canonical_dir.is_dir() else 0
    legacy_svgs = len(list(legacy_dir.glob("*.svg"))) if legacy_dir.is_dir() else 0

    if len(data["icons"]) != canonical_svgs:
        errors.append(
            f"Índice de íconos: {len(data['icons'])} entradas en 'icons', "
            f"pero hay {canonical_svgs} SVG en material-symbols-outlined/."
        )
    if len(data["legacy_extra_icons"]) != legacy_svgs:
        errors.append(
            f"Índice de íconos: {len(data['legacy_extra_icons'])} entradas en "
            f"'legacy_extra_icons', pero hay {legacy_svgs} SVG en legacy-extra/."
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida la estructura y enlaces del repositorio.")
    parser.add_argument(
        "-q", "--quiet", action="store_true", help="Muestra solo errores en caso de fallo."
    )
    args = parser.parse_args()

    errors: list[str] = []
    check_required_files(errors)
    check_skill_frontmatter(errors)
    main_docs, all_docs = collect_markdown_files()
    check_links(all_docs, errors)
    check_single_root_source(errors)
    check_line_limits(main_docs, errors)
    check_python_scripts(errors)
    check_icon_index(errors)

    if errors:
        print(f"Validación fallida ({len(errors)} error{'es' if len(errors) != 1 else ''}):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    if not args.quiet:
        print(
            f"OK: {len(main_docs)} guías/docs principales, {len(all_docs)} Markdown "
            f"verificados, scripts Python e índice de íconos íntegros."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
