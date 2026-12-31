# Navegación Local

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Pestañas horizontales y verticales (`tabs`)

```css
.tabs { display: flex; gap: 18px; border-bottom: 1px solid var(--border-divider); overflow-x: auto; }
.tab-btn {
  position: relative; background: transparent; border: none; padding: 8px 2px;
  color: var(--fg-muted); font-size: 13.5px; font-weight: 500; white-space: nowrap;
  cursor: pointer; user-select: none; transition: color var(--dur-mid) var(--ease-ui);
}
.tab-btn::after {
  content: ""; position: absolute; left: 50%; bottom: -1px; width: 100%; height: 2px;
  border-radius: 3px; background: var(--accent);
  transform: translateX(-50%) scaleX(0); opacity: 0;
  transition: transform var(--dur-slider) var(--ease-ui), opacity var(--dur-slider) var(--ease-ui);
}
.tab-btn:hover:not(.active):not(:disabled) { color: var(--fg-strong); }
.tab-btn.active { color: var(--fg); }
.tab-btn.active::after { transform: translateX(-50%) scaleX(1); opacity: 1; }
.tab-btn:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; border-radius: 6px; }
```

- **Verticales** (p. ej. subsecciones de ajustes): usar `.nav-item` con `role="tab"` y `aria-selected`, borde izquierdo opcional `2px solid var(--accent)` en lugar de subrayado.

## 2. Rutas de navegación (`breadcrumbs`)

```css
.breadcrumb { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; font-size: 12.5px; color: var(--fg-muted); }
.breadcrumb a { color: var(--fg-muted); text-decoration: none; }
.breadcrumb a:hover { color: var(--fg); text-decoration: underline; }
.breadcrumb [aria-current="page"] { color: var(--fg); font-weight: 500; }
```

- En rutas largas (> 4 niveles) o móvil, colapsar intermedios en `…` dentro de un `.popover-menu`.

## 3. Índices laterales internos (`table of contents`)

- Lista vertical fija (`position: sticky; top: 72px;`), texto `12.5px`, `--fg-muted`, sangría de `12px` por nivel de encabezado, sección visible resaltada en `--link` con borde izquierdo `2px solid var(--accent)`.

## 4. Paginación, carga infinita y retorno

- **Paginación numérica**: botones `32px × 32px`, borde `--border`, radio `--radius-control`, `tabular-nums`; activa en `--accent` / `--accent-fg`. Incluir `Anterior` / `Siguiente` con `aria-label` y `disabled`.
- **Carga infinita**: mostrar `.skeleton` / `.spinner` al final al cargar; incluir botón alternativo `Cargar más` para accesibilidad y control manual.
- **Navegación de retorno**: enlace/botón `.btn-ghost --sm` con flecha izquierda arriba del título (ej. `← Volver a proyectos`).
