# Tooltips y Menús

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Popovers, menús desplegables y contextuales

```css
.popover-menu {
  position: absolute; z-index: var(--z-dropdown); min-width: 200px; padding: 6px;
  background: var(--surface-elevated); border: 1px solid var(--border-strong);
  border-radius: var(--radius-group); box-shadow: var(--shadow-popover);
}
.popover-item {
  width: 100%; display: flex; align-items: center; gap: 8px; padding: 8px 10px;
  border: none; border-radius: var(--radius-sm); background: transparent;
  color: var(--fg-secondary); font-size: 13px; text-align: left; cursor: pointer;
}
.popover-item:hover:not(:disabled) { background: var(--surface-hover); color: var(--fg); }
.popover-item:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: -2px; }
.popover-item:disabled { opacity: 0.45; cursor: not-allowed; }
.popover-item--danger { color: var(--danger); }
.popover-sep { height: 1px; background: var(--border-divider); margin: 4px 6px; }
```

- **Menú contextual**: mismo estilo `.popover-menu`, posicionado junto al cursor con ajuste automático para no salir del viewport; soporta flechas, `Enter` y `Esc`.
- **Popover interactivo**: admite formulario corto o filtros; incluye cierre con `Esc` y clic fuera.

## 2. Tooltips informativos y tarjetas de vista previa (`hover card`)

```css
.tooltip {
  position: fixed; z-index: var(--z-tooltip); max-width: 260px; padding: 6px 10px;
  background: var(--surface-elevated); border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm); box-shadow: var(--shadow-popover);
  color: var(--fg); font-size: 12px; line-height: 1.4; pointer-events: none;
}
```

- **Tooltip**: retardo de aparición `300ms–400ms`, se activa también con foco de teclado (`:focus-visible`), `role="tooltip"`. Nunca esconder información crítica solo dentro de un tooltip.
- **Hover card**: ancho `260px–320px`, `padding: 12px 14px`, permite interactuar brevemente dentro de la tarjeta (ej. ver perfil o enlace).
