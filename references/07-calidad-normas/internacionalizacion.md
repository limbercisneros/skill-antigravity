# Internacionalización (i18n) y RTL

Reglas para que la UI soporte múltiples idiomas y formatos regionales sin romperse.

## 1. Holgura para expansión de texto

- Contemplar **+30% a +40% de longitud** al traducir (ej. inglés → español/alemán) en botones, tabs, badges, cabeceras de tabla y sidebar.
- Nunca fijar `width` rígido en botones o pestañas con texto; usar `min-width` y `padding`.
- Permitir `flex-wrap: wrap` en barras de filtros y cabeceras estrechas.

## 2. Formatos regionales y pluralización

- Usar las APIs nativas `Intl.DateTimeFormat`, `Intl.NumberFormat` y `Intl.RelativeTimeFormat` respetando el locale activo (separadores decimales, orden de fecha, símbolo y posición de moneda).
- Evitar concatenar strings manualmente para plurales; usar `Intl.PluralRules` o claves de traducción (`one`, `other`).
- Mantener `font-variant-numeric: tabular-nums` en montos y fechas tabulares.

## 3. Soporte RTL (derecha a izquierda)

- Preferir **propiedades lógicas CSS** en componentes nuevos: `margin-inline-start`, `padding-inline-end`, `border-inline-start`, `inset-inline-end` en lugar de `left`/`right`.
- Cuando `[dir="rtl"]` esté activo, espejar únicamente íconos direccionales (flechas, chevrons, progreso), no íconos universales (lupa, check, reloj, marca).
