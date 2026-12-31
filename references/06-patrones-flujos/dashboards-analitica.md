# Dashboards y Analítica

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Estructura de la vista

1. **Cabecera y barra global de filtros**: título `h2` + selector de periodo (presets `7d`, `30d`, `90d`, rango custom), filtros globales (`.filter-chip` / `.select-pill`), indicador de **última actualización** (`tabular-nums`, `--fg-muted`) y botón refrescar/exportar.
2. **Fila de indicadores clave (KPI)**: grilla `repeat(auto-fit, minmax(220px, 1fr))` con `.kpi-card`, cifra principal `28px` (`tabular-nums`), badge delta de comparativa temporal (`--success` / `--danger` / `--neutral` + flecha direccional) y sparkline o donut gauge opcional.
3. **Bloques principales de visualización**: grilla 12 columnas (ej. 8 cols serie temporal + 4 cols distribución donut/lista) con tarjetas `.card` y paleta `--chart-1..6`.
4. **Detalle tabular**: `.table-wrap` abajo con ordenamiento y exportación.

## 2. Comparativas temporales y paneles reorganizables

- **Comparativas**: mostrar explícitamente contra qué periodo se compara (`vs. 30 días anteriores`) con trazo discontinuo secundario en gráficos.
- **Paneles reorganizables**: solo cuando el usuario necesite personalizar vistas; usar asa explícita (ver [listas-colecciones.md](../04-contenedores-datos/listas-colecciones.md)), vista previa de hueco con borde `--accent` punteado y botón `Restablecer diseño`.
- **Carga**: mostrar `.skeleton` con las mismas dimensiones de cada KPI y gráfico para evitar saltos visuales (CLS).
