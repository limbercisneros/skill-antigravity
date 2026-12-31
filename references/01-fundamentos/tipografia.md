# Tipografía

Usa `--font-sans`, `--font-mono` y tokens de tinta de [colores-temas.md](./colores-temas.md).

## 1. Familias y pesos

- **UI principal (`--font-sans`)**: `Inter`, fallback `system-ui, -apple-system, sans-serif`. Pesos: `400`, `500`, `600`, `700`.
- **Código y datos técnicos (`--font-mono`)**: `'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace` (rutas, comandos, IDs, diffs, snippets). Pesos: `400`, `500`, `600`.
- **Base**: `font-size: 16px` en `html`, UI de escritorio `13px–14px`, `-webkit-font-smoothing: antialiased`.

## 2. Escala jerárquica

| Nivel / Rol | Tamaño | Peso | Tracking / Line-height | Color |
| :--- | :--- | :--- | :--- | :--- |
| `h1` — Título principal / cifra hero | `24px`–`32px` | `700` (`500` cifra) | `-0.02em` / `1.2` | `--fg` |
| `h2` — Título de vista / sección mayor | `18px`–`20px` | `600` | `-0.015em` / `1.3` | `--fg` |
| `h3` — Título de modal / card | `15px`–`16px` | `600` | `-0.01em` / `1.35` | `--fg` |
| `<select>` móvil | `16px` | `400` | `0` / `1.2` | `--fg` *(evita zoom iOS)* |
| `h4` — Título de grupo | `13.5px`–`14px` | `600` | `0` / `1.4` | `--fg` |
| Cuerpo / fila / menú | `13px`–`13.5px` | `400` cuerpo / `500` fila | `0` / `1.45` | `--fg-strong` / `--fg-secondary` |
| Subtítulo / botón / label | `12.5px`–`13px` | `400`–`500` | `0` / `1.3`–`1.45` | `--fg-muted` / `--fg-strong` |
| Descripción / hint / error | `12px` | `400`–`500` | `0` / `1.45` | `--fg-muted` / `--danger` |
| Código inline | `12px`–`12.5px` | `500` | `0` / `1.35` | `--code-fg` |
| Micro-título `uppercase` / `th` / badge / `kbd` | `10.5px`–`11px` | `600` | `0.06em`–`0.07em` | `--fg-subtle` / `--fg-muted` |

## 3. Reglas clave

- **Números tabulares**: obligatorio `font-variant-numeric: tabular-nums` en KPIs, tablas numéricas, contadores, precios, ejes de gráficos y sliders.
- **Combinación de pesos inline**: en selectores compactos (ej. modelo/modo), nombre en `600` (`--fg`) + variante en `400` (`--fg-muted`).
- **Truncado de texto**:
  - Una línea: `.truncate { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }`.
  - Múltiples líneas: `.line-clamp-2 { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }`.
- **Enlaces**: `color: var(--link); text-decoration: none; font-weight: 500;`, subrayado en `:hover`, foco `:focus-visible` con `outline: 2px solid var(--accent-hover); outline-offset: 2px; border-radius: 4px;`.
