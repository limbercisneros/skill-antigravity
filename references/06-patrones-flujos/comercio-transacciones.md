# Comercio y Transacciones

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Catálogos en grilla y fichas de detalle

- **Catálogo**: grilla fluida `repeat(auto-fill, minmax(240px, 1fr))`, tarjetas `.card` con imagen `aspect-ratio: 4/3`, título `2 líneas máx.`, precio en `tabular-nums`, badge de disponibilidad (`--success` / `--warning` / `--danger`) y acción rápida.
- **Ficha de detalle**: 2 columnas en escritorio (galería izquierda + resumen, variantes, cantidad y CTA `.btn-primary --lg` derecha) + acordeones de especificaciones/envío abajo.

## 2. Carrito lateral y pago por pasos

- **Carrito lateral**: drawer derecho (`width: min(100vw, 400px)`), lista de ítems con miniatura, control `- / +` y eliminar, resumen subtotal/impuestos/envío (`tabular-nums`) y CTA `Continuar al pago` fijo abajo.
- **Checkout por pasos**: stepper superior (`Envío → Pago → Confirmación`), columna principal de formularios (`.field`, [validacion-formularios.md](../02-acciones-entradas/validacion-formularios.md)) y columna lateral fija con resumen del pedido.

## 3. Tablas de precios y comprobantes

- **Comparativa de planes**: columnas alineadas con nombre, precio (`tabular-nums`), toggle `Mensual | Anual` (`.segmented-pill`), lista de beneficios con check `--success` y un único plan destacado con borde `--accent` + cinta `.badge--accent` (`Recomendado`).
- **Comprobante / recibo**: tarjeta limpia con ícono check `--success`, número de orden (`--font-mono`), desglose tabular, botón `Descargar PDF` y `Volver`.
