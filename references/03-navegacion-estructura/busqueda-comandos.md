# Búsqueda y Comandos

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Búsqueda global con autocompletado

- Disparador: `.search-pill` con ícono lupa a la izquierda y `.kbd-chip` (`Ctrl+K` / `⌘K`) a la derecha.
- Debounce de `150ms–250ms` antes de consultar resultados; mostrar `.spinner` inline si la petición tarda > `250ms`.
- Resultados agrupados por categoría (micro-título `uppercase`, `10.5px`, `--fg-subtle`): `Recientes`, `Archivos`, `Acciones`, `Ajustes`.

## 2. Paleta de comandos por teclado (`Command Palette`)

- Modal compacto centrado arriba (`margin-top: 12vh`, ancho `min(100%, 560px)`), `--surface-elevated`, borde `1px solid var(--border-strong)`, `--radius-modal`, `--shadow-modal`.
- Input superior sin borde (`font-size: 15px`, `padding: 14px 16px`), divisor `1px solid var(--border-divider)`.
- Lista desplazable (`max-height: 50vh`) con ítem seleccionado en `--surface-active` (`role="option"`, `aria-selected="true"`).
- Pie informativo compacto con atajos (`↑↓ Navegar`, `↵ Ejecutar`, `Esc Cerrar`).

## 3. Historial reciente y resaltado de coincidencias

- **Historial**: mostrar últimas 3–5 búsquedas al abrir el input vacío, con opción `Limpiar` (`.btn-ghost --sm`).
- **Resaltado**: envolver coincidencias con `<mark class="match">`, fondo `var(--accent-soft)`, color `var(--fg)`, `border-radius: 3px; padding: 0 2px; font-weight: 600;`.
- **Sin coincidencias**: mostrar mensaje conciso (`Sin resultados para "…"`) + sugerencia o acción de limpieza.
