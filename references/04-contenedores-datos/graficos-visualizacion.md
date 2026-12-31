# Gráficos y Visualización de Datos

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Paleta de series (`--chart-1` a `--chart-6`)

| Token | Oscuro | Claro | Uso |
| :--- | :--- | :--- | :--- |
| `--chart-1` | `#60A5FA` (Azul) | `#1D4ED8` | Serie principal |
| `--chart-2` | `#4ADE80` (Verde) | `#15803D` | Meta / positivo |
| `--chart-3` | `#38BDF8` (Cian) | `#0369A1` | Comparativa / info |
| `--chart-4` | `#C084FC` (Violeta) | `#7E22CE` | IA / automatizaciones / categoría |
| `--chart-5` | `#F87171` (Rojo) | `#B91C1C` | Crítico / errores |
| `--chart-6` | `#FACC15` (Amarillo) | `#A16207` | Precaución / umbral |

- Pista vacía o fondo de barra/anillo: `var(--surface-track)`.

## 2. Tipos de gráfico y criterios visuales

- **Líneas y áreas**: trazo `2px`, área con opacidad `10%–14%` desvaneciendo a transparente; puntos visibles en hover/foco.
- **Barras y columnas**: radios redondeados `4px` en el extremo de valor, separación entre grupos clara; evitar > 6 series simultáneas.
- **Circulares / donut**: reservar para ≤ 5 categorías; preferir donut con total central (`tabular-nums`) y leyenda lateral.
- **Dispersión y mapas de calor**: escala de opacidad o gradiente secuencial del mismo azul (`--accent-soft` → `--accent`) para intensidad.
- **Indicadores circulares (donut gauge)**: SVG `16px` (toolbar) o `24px–28px` (fila/KPI), `stroke-width: 2.5px`, `stroke-linecap: round`.
- **Minigráficos (`sparklines`)**: sin ejes ni grilla, trazo `1.5px` en `--chart-1`/`--chart-2`/`--chart-5`.

## 3. Ejes, grillas, leyendas y tooltips

- **Grillas**: líneas horizontales `1px` en `var(--border-divider)`.
- **Ejes**: etiquetas `12px`, `var(--fg-muted)`, cifras con `tabular-nums`.
- **Leyendas**: fila con `flex-wrap: wrap; gap: 12px 16px;`, punto `8px` `--chart-*` y label `12px` `--fg-secondary`.
- **Tooltips**: estilo `.tooltip` (`--surface-elevated`, `--border-strong`, `--shadow-popover`, `tabular-nums`, `z-index: var(--z-tooltip)`).
- **Accesibilidad**: incluir tabla o resumen textual alternativo (`sr-only` o toggle `Ver datos`) y no depender solo del color para distinguir series.
