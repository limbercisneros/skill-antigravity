# Multimedia

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Reproductores de video y audio

- Contenedor con `aspect-ratio: 16 / 9`, `border-radius: var(--radius-group)`, `border: 1px solid var(--border-card)`, `overflow: hidden`.
- Controles inferiores con barra de progreso en `--accent`, tiempos en `tabular-nums`, atajos de teclado (`Space`, `M`, `F`, flechas) y soporte para subtítulos.
- Reproductor de audio compacto: superficie `--card`, botón circular play/pausa, onda/track en `--surface-track` + `--accent`, velocidad (`1x`, `1.5x`, `2x`).

## 2. Galerías, carruseles y visor ampliado (`lightbox`)

- **Galería**: grilla responsive con `aspect-ratio` consistente (`4/3` o `1/1`), `gap: 12px`.
- **Carrusel**: botones `.btn-icon` anterior/siguiente con `aria-label`, indicadores discretos (`--surface-track` / `--accent`), soporte de teclado y swipe móvil.
- **Visor ampliado**: overlay `--backdrop` (`z-index: var(--z-modal)`), controles de zoom (`-`, `100%`, `+`, ajustar), descarga y cierre (`Esc` / `×`).

## 3. Recortador, mapas y visores de documentos

- **Recortador de imágenes**: guía de encuadre con `aspect-ratio` fijo, velo exterior oscuro y botones `Cancelar` / `Aplicar recorte`.
- **Mapas embebidos**: bordes `--border-card` y `--radius-group`, adaptar tema oscuro/claro cuando el proveedor lo soporte.
- **Visores de documentos (PDF/preview)**: barra superior sticky con navegación de página (`tabular-nums`), zoom y botón descargar/imprimir.
