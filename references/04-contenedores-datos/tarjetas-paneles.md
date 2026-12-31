# Tarjetas y Paneles

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Variantes de tarjeta

```css
.card, .group-card {
  background: var(--card);
  border: 1px solid var(--border-card);
  border-radius: var(--radius-card);
}
.card { padding: 16px 18px; }
.card--horizontal { display: flex; align-items: center; gap: 16px; }
.card--interactive { cursor: pointer; transition: background var(--dur-fast) var(--ease-ui), border-color var(--dur-fast) var(--ease-ui); }
.card--interactive:hover { background: var(--surface-elevated); border-color: var(--border-strong); }
.card--interactive:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: 2px; }
.card--selected, .card[aria-selected="true"] { border-color: var(--accent); background: var(--accent-soft); }

.group-card { border-radius: var(--radius-group); overflow: hidden; }
.group-row { display: flex; justify-content: space-between; align-items: center; gap: 16px; min-height: 48px; padding: 12px 16px; }
.group-row + .group-row { border-top: 1px solid var(--border-divider); }
.row-title { font-size: 13.5px; font-weight: 500; color: var(--fg); }
.row-desc { font-size: 12px; color: var(--fg-muted); margin-top: 2px; }
```

- **KPI / métricas**: label `12px` `--fg-muted`, cifra `28px` peso `600` (`tabular-nums`), badge semántico de delta opcional y anillo donut opcional (ver [graficos-visualizacion.md](./graficos-visualizacion.md)).
- **Perfil o producto**: imagen con `aspect-ratio` fijo (`1/1` avatar o `4/3` preview) + título + metadatos concisos + acción única al pie.

## 2. Acordeones, paneles colapsables y divisores

```css
.accordion { background: var(--card); border: 1px solid var(--border-card); border-radius: var(--radius-group); overflow: hidden; }
.accordion-trigger {
  width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 12px;
  padding: 12px 16px; border: none; background: transparent; color: var(--fg);
  font-size: 13.5px; font-weight: 500; text-align: left; cursor: pointer;
}
.accordion-trigger:hover { background: var(--surface-hover); }
.accordion-trigger:focus-visible { outline: 2px solid var(--accent-hover); outline-offset: -2px; }
.accordion-trigger[aria-expanded="true"] .accordion-chevron { transform: rotate(180deg); }
.accordion-chevron { transition: transform var(--dur-fast) var(--ease-ui); color: var(--fg-muted); }
.accordion-panel { padding: 0 16px 14px; border-top: 1px solid var(--border-divider); font-size: 13px; color: var(--fg-secondary); }
.divider { height: 1px; border: 0; background: var(--border-divider); margin: 16px 0; }
```
