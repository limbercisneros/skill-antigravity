# Rendimiento y Estados Borde

Criterios para mantener fluidez y estabilidad visual ante datos extremos o conexiones lentas.

## 1. Textos extremos, vacíos y límites numéricos

- **Textos muy largos**: aplicar `min-width: 0` en hijos flex/grid, `.truncate` en una línea o `.line-clamp-2` en tarjetas, y `overflow-wrap: anywhere` en URLs/tokens largos. Probar siempre con palabras de 40+ caracteres sin espacios.
- **Valores vacíos o nulos**: mostrar guion largo `—` (`--fg-muted`) en celdas/KPIs sin dato, nunca `null`, `undefined` o `NaN`.
- **Números extremos**: usar `tabular-nums`, abreviar en KPIs compactos (`1.2M`, `45.3K`) con valor exacto en tooltip o vista de detalle, y manejar `0` / negativos explícitamente.

## 2. Listas extensas, carga diferida y CLS

- **Virtualización**: activar renderizado virtual (ventana visible + overscan) cuando una lista o tabla supere ~`200–300` filas simultáneas.
- **Carga diferida (`lazy loading`)**: `loading="lazy"` en imágenes fuera del primer pantallazo y `code splitting` para modales/gráficos pesados.
- **Prevención de saltos visuales (CLS)**:
  - Reservar siempre `aspect-ratio` en imágenes/videos.
  - Usar `.skeleton` del mismo alto que el contenido real.
  - Aplicar `tabular-nums` en contadores/porcentajes/sliders y `min-width` en botones que alternan a estado `Guardando…`.
