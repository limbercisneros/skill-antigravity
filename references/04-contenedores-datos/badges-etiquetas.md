# Badges y Etiquetas

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Etiquetas semánticas de estado (`badges`)

```css
.badge {
  display: inline-flex; align-items: center; gap: 5px; padding: 2px 9px;
  border-radius: var(--radius-badge); font-size: 11px; font-weight: 600;
  line-height: 1.4; border: 1px solid transparent; white-space: nowrap;
}
.badge--accent  { background: var(--accent-soft);  border-color: var(--accent-border);  color: var(--link); }
.badge--success { background: var(--success-soft); border-color: var(--success-border); color: var(--success); }
.badge--danger  { background: var(--danger-soft);  border-color: var(--danger-border);  color: var(--danger); }
.badge--warning { background: var(--warning-soft); border-color: var(--warning-border); color: var(--warning); }
.badge--info    { background: var(--info-soft);    border-color: var(--info-border);    color: var(--info); }
.badge--purple  { background: var(--purple-soft);  border-color: var(--purple-border);  color: var(--purple); }
.badge--neutral { background: var(--neutral-soft); border-color: var(--neutral-border); color: var(--neutral); }
```

- **Uso**: `accent` (activo principal), `success` (completado/sano), `danger` (error/crítico), `warning` (precaución), `info` (informativo/sync), `purple` (IA/automatización/categoría), `neutral` (pausado/borrador/inactivo).

## 2. Chips seleccionables o eliminables

```css
.filter-chip {
  display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px;
  border-radius: var(--radius-pill); border: 1px solid var(--border);
  background: transparent; color: var(--fg-secondary); font-size: 12.5px; font-weight: 500;
  cursor: pointer; user-select: none;
  transition: background var(--dur-fast) var(--ease-ui), border-color var(--dur-fast) var(--ease-ui), color var(--dur-fast) var(--ease-ui);
}
.filter-chip:hover:not(:disabled) { background: var(--surface-hover); color: var(--fg); }
.filter-chip[aria-pressed="true"] { background: var(--accent-soft); border-color: var(--accent-border); color: var(--link); }
.filter-chip:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }
```

- Para chips **eliminables**: incluir botón `×` interno (`aria-label="Quitar filtro …"`).

## 3. Contadores, puntos indicadores, `kbd` y cintas de destaque

- **Contadores y `kbd`**: `padding: 2px 8px; border-radius: var(--radius-pill); background: var(--surface-kbd); color: var(--fg-secondary); font-size: 11px; font-weight: 500; font-variant-numeric: tabular-nums;` (`--font-mono` en `.kbd-chip`).
- **Punto indicador (`status dot`)**: círculo `8px × 8px` en color semántico (`--success`, `--warning`, `--danger`, `--neutral`) junto a texto o sobre avatar (con borde `2px solid var(--bg)`).
- **Cinta de destaque (`ribbon`)**: reservar para casos excepcionales (ej. `Recomendado` en tabla de precios), usar `.badge--accent` alineada al borde superior sin recargar el diseño.
