# Elevación y Superficies

Usa los tokens `--shadow-*`, `--blur-*` y `--z-*` definidos en [colores-temas.md](./colores-temas.md).

## 1. Niveles de sombra y elevación

La jerarquía en escritorio se comunica primero con **escalón de luminancia (`--bg` → `--sidebar` → `--surface-elevated`) + borde `1px` de alto contraste**.

| Nivel | Token | Oscuro | Claro | Uso |
| :--- | :--- | :--- | :--- | :--- |
| 0 — Integrado | `--shadow-card` | `none` | `none` | Sidebar, tarjetas, tablas, grupos |
| 1 — Flotante cercano | `--shadow-popover` | `0 12px 32px rgba(0,0,0,0.58)` | `0 10px 28px rgba(15,23,42,0.14)` | Popovers, menús, tooltips, toasts |
| 2 — Overlay mayor | `--shadow-modal` | `0 24px 64px rgba(0,0,0,0.72)` | `0 24px 60px rgba(15,23,42,0.22)` | Modales y drawers sobre `--backdrop` |
| Indicador táctil | `--shadow-indicator` | `0 2px 10px rgba(0,0,0,0.55)` | `0 2px 8px rgba(15,23,42,0.16)` | Pastilla deslizante |

## 2. Capas de superposición (`z-index`)

`--z-base` (`0`) < `--z-sticky` (`10`) < `--z-header` (`50`) < `--z-dropdown` (`100`) < `--z-drawer` (`850`) < `--z-nav` (`900`) < `--z-modal` (`1000`) < `--z-tooltip` (`1050`) < `--z-toast` (`1100`).

## 3. Desenfoques, opacidades y gradientes

- **Blur selectivo**: solo en elementos flotantes (`--blur-overlay: blur(10px)` en nav pill sobre `--surface-overlay`, `--blur-modal: blur(4px)` en `--backdrop`). Nunca en paneles de lectura ni tarjetas en línea. Incluir `-webkit-backdrop-filter`.
- **Opacidades de estado**: `disabled` `0.45`, `active` `0.88` (circulares `0.82`), ícono deshabilitado en toolbar `0.35`.
- **Gradientes**: prohibidos como decoración. Permitidos solo en relleno funcional de `range-slider` y *shimmer* de `.skeleton`.

## 4. Divisores visuales

- Horizontal dentro de tarjetas/grupos: `1px solid var(--border-divider)`.
- Vertical entre sidebar y lienzo: **omitido** cuando existe contraste directo `--sidebar` vs `--bg`.
- En contraste alto, evitar bordes anidados innecesarios (una caja exterior por grupo).
