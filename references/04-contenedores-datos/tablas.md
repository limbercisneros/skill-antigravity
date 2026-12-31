# Tablas

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Estructura base, densidad y cabecera fija

```css
.table-wrap { width: 100%; overflow-x: auto; background: var(--card); border: 1px solid var(--border-card); border-radius: var(--radius-group); }
.data-table { width: 100%; border-collapse: collapse; font-size: 13px; }
.data-table thead th {
  position: sticky; top: 0; z-index: var(--z-sticky);
  padding: 10px 14px; background: var(--surface-elevated);
  border-bottom: 1px solid var(--border); color: var(--fg-muted);
  font-size: 11px; font-weight: 600; letter-spacing: 0.06em;
  text-transform: uppercase; text-align: left; white-space: nowrap;
}
.data-table tbody td { padding: 11px 14px; border-bottom: 1px solid var(--border-divider); color: var(--fg-secondary); }
.data-table--compact tbody td { padding: 7px 10px; font-size: 12.5px; }
.data-table tbody tr:last-child td { border-bottom: none; }
.data-table tbody tr:hover { background: var(--surface-hover); }
.data-table tbody tr[aria-selected="true"] { background: var(--accent-soft); color: var(--fg); }
.data-table tfoot td { padding: 10px 14px; background: var(--surface-elevated); border-top: 1px solid var(--border); font-weight: 600; color: var(--fg); }
.data-table .num { text-align: right; font-variant-numeric: tabular-nums; }
.col-sticky { position: sticky; left: 0; z-index: 2; background: inherit; border-right: 1px solid var(--border-divider); }
```

## 2. Ordenamiento, filtros, búsqueda y filas expandibles

- **Barra superior**: `.search-pill` + `.select-pill` + chips de filtro (`.filter-chip`).
- **Ordenamiento**: botón en `<th>` con ícono `14px` y `aria-sort="ascending" | "descending" | "none"`.
- **Filas expandibles**: chevron `.btn-icon` en primera columna (`aria-expanded`), fila de detalle con `--surface-elevated`.

## 3. Selección múltiple, edición en línea y acciones masivas

- **Selección**: checkbox maestro con estado `indeterminate` en `<th>`. Al seleccionar ≥ 1 fila, mostrar barra flotante de acciones masivas (`N seleccionados` + acciones + `Cancelar`).
- **Edición en línea**: doble clic o ícono editar transforma celda en `.input` compacto; `Enter` guarda, `Esc` cancela.
- **Acciones por fila**: última columna alineada a la derecha (`.btn-icon` para 1–2 acciones, `⋯` → `.popover-menu` para ≥ 3).

## 4. Adaptación móvil

- Scroll horizontal seguro dentro de `.table-wrap`; en `< 768px`, para tablas simples, alternar a lista de `.group-card` con pares `etiqueta / valor` (`tabular-nums`).
