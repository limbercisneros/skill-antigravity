# Accesibilidad

Normas obligatorias de accesibilidad en ambos modos (`dark` y `light` de alto contraste).

## 1. Contraste mínimo (WCAG AA / AAA)

- Texto principal (`--fg`, `--fg-strong`): ≥ `12:1` (actual > `19:1`).
- Texto secundario y muted (`--fg-secondary`, `--fg-muted`): ≥ `7:1`.
- Placeholders / micro-títulos (`--fg-subtle`): ≥ `4.5:1`.
- Botón primario sólido (`--accent-fg` sobre `--accent`): `5.17:1` oscuro / `6.70:1` claro.
- Badges, alertas y gráficos: contrastados en ambos modos y acompañados de ícono/etiqueta (nunca comunicar estado solo por color).

## 2. Teclado y enfoque visible

- **Navegación íntegra por teclado**: todo control interactivo alcanzable con `Tab`, operable con `Enter`/`Space`, menús/listas con flechas y overlays cerrables con `Esc`.
- **Enfoque visible obligatorio**: botones/links/tabs/menús usan `outline: 2px solid var(--accent-hover); outline-offset: 2px;` (`-2px` en bordes internos); inputs/toggles/sliders usan `box-shadow: 0 0 0 3px var(--accent-ring);`.
- **Captura de foco (*focus trap*)**: obligatoria dentro de modales y drawers, devolviendo el foco al disparador al cerrarse.

## 3. Semántica, ARIA y áreas táctiles

- Usar HTML semántico (`<button>`, `<nav>`, `<main>`, `<header>`, `<label>`, `<table>`) antes de recurrir a `<div>`.
- Botones solo ícono: `aria-label` obligatorio. Íconos decorativos: `aria-hidden="true"`.
- Estados dinámicos: `aria-invalid`, `aria-expanded`, `aria-selected`, `aria-pressed`, `aria-sort`, `aria-current="page"`, `aria-busy`, `role="dialog"`, `aria-modal="true"`, `role="status"` / `role="alert"`.
- **Áreas táctiles mínimas**: `32px–40px` en escritorio/móvil (`44px` ideal en acciones principales móviles). `<select>` en móvil ≥ `16px`.
- Respetar `@media (prefers-reduced-motion: reduce)` y `@media (forced-colors: active)`.
