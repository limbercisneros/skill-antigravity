# Iconografía e Ilustración

Usa los tokens de tinta y borde definidos en [colores-temas.md](./colores-temas.md).

## 1. Estándar de íconos

- **Estilo único**: íconos lineales monocromáticos (**outline**). Colección local incluida en esta skill: **Material Symbols Outlined** (`3,949` SVG en `resources/icons/material-symbols-outlined/`, ver [material-symbols-outlined.md](./material-symbols-outlined.md) e [íconos no disponibles](./catalogo-iconos-no-disponibles.md)). Compatible también con **Lucide** o **Heroicons outline** cuando el proyecto ya los utilice.
- **Sin mezclas**: no combinar íconos rellenos y outline en la misma barra o menú. Única excepción: un ícono de marca o modelo multicolor diminuto en selectores o composers.
- **Color**: hereda `currentColor` (`--fg-secondary` en reposo, `--fg` activo, `--fg-subtle` en `(i)`, `opacity: 0.35` deshabilitado). Los SVG locales de Material Symbols Outlined ya incluyen `fill="currentColor"` (no aplicarles `stroke-width`).
- **Alineación**: centrar ópticamente junto al texto con `display: inline-flex; align-items: center; gap: 8px;` y `flex-shrink: 0`.

| Contexto | Tamaño | `stroke-width` |
| :--- | :--- | :--- |
| `(i)` informativo / ordenamiento en tabla | `14px` | `1.5px` |
| Estándar (sidebar, filas, botones, inputs) | `16px` | `1.6px`–`1.75px` |
| Toolbar superior / acciones clave | `18px` | `1.6px`–`1.75px` |
| Mini donut / anillo en toolbar | `16px` | `2.5px` |
| Donut en fila / KPI | `24px`–`28px` | `2.5px` |
| Empty state (ícono destacado) | `32px`–`40px` | `1.5px` |

## 2. Avatares y logotipos

- **Avatares**: circulares (`50%`), `flex-shrink: 0`, tamaños `24px` (inline/menciones), `28px` (sidebar/listas), `32px` (cabecera), `40px`–`64px` (perfil). Sin imagen: inicial en peso `600` sobre `--accent` (`--accent-fg`) o `--surface-control` con borde `--border-strong`.
- **Logotipos**: monocromático adaptativo (`--fg`) o variante oficial; mantener zona de respiro mínima igual a la mitad de su altura y nunca distorsionar proporción.

## 3. Relaciones de aspecto y placeholders

- Declarar siempre `aspect-ratio` + `object-fit: cover` para evitar saltos de layout (CLS): `1 / 1` (avatares/miniaturas), `4 / 3` (cards con preview), `16 / 9` (banners/capturas/video).
- Placeholders de carga: `.skeleton` con el mismo `aspect-ratio` y `border-radius`.

## 4. Criterio para ilustraciones

- Estética geométrica limpia, minimalista y monocromática con acento puntual **Azul** (`--accent`) que funcione igual de bien sobre `--bg` oscuro y claro.
- Evitar ilustraciones recargadas, gradientes estridentes o estilos caricaturescos en vistas técnicas o de productividad.
