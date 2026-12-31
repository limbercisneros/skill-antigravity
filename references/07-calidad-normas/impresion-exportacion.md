# Impresión y Exportación

Normas para generar documentos legibles en papel, PDF y archivos de datos.

## 1. Estilos dedicados para impresión (`@media print`)

```css
@media print {
  :root, [data-theme="dark"], [data-theme="light"] {
    color-scheme: light;
    --bg: #FFFFFF;
    --card: #FFFFFF;
    --fg: #000000;
    --fg-secondary: #1F2937;
    --fg-muted: #4B5563;
    --border-card: #9CA3AF;
    --border-divider: #D1D5DB;
  }
  .sidebar, .nav-float, .toast-stack, .btn-fab, .no-print { display: none !important; }
  body { background: #FFFFFF; color: #000000; }
  .card, .group-card, .table-wrap, tr, figure { break-inside: avoid; page-break-inside: avoid; }
  h1, h2, h3 { break-after: avoid; page-break-after: avoid; }
}
```

## 2. Vistas preparadas para PDF y saltos de página

- Definir márgenes de página con `@page { margin: 16mm; }` y, si aplica, encabezados/pies discretos con título, fecha de generación y número de página (`tabular-nums`).
- Expandir acordeones o tablas paginadas relevantes si el usuario exporta un informe completo.
- Mostrar URL legible junto a enlaces importantes solo en impresión (`a[href]::after`).

## 3. Controles de exportación de datos

- Usar botón `.btn-secondary` o `.btn-split` (`Exportar` → menú con `CSV`, `JSON`, `PDF` o `PNG` en gráficos).
- Indicar alcance (ej. `Exportar filas seleccionadas (12)` vs `Exportar todo`), mostrar estado de carga durante generación y confirmar descarga con toast.
