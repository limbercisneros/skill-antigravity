# Onboarding y Ayuda

Usa exclusivamente los tokens definidos en [colores-temas.md](../01-fundamentos/colores-temas.md).

## 1. Bienvenida y recorridos guiados

- **Bienvenida**: vista limpia centrada (`max-width: 560px`), título claro + 1 frase de valor + máximo 3 preguntas/pasos de configuración inicial + opción `Omitir por ahora` (`.btn-ghost`).
- **Recorridos guiados (`product tours`)**: popover compacto (`max-width: 300px`) con indicador `1 de 4` (`tabular-nums`), foco sutil sobre el elemento objetivo, botones `Omitir` / `Siguiente` (`Esc` siempre permite salir).

## 2. Listas de primeros pasos y avisos de novedades

- **Checklist de inicio**: `.group-card` con barra de progreso `.progress-track` arriba y filas con círculo check (`--success` al completar) + acción directa. Permitir ocultar o minimizar una vez completado o descartado.
- **Novedades (`changelog`)**: drawer derecho con entradas ordenadas por fecha (`tabular-nums`), badge semántico (`--info` Nuevo, `--success` Mejora, `--purple` IA) y descripción breve.

## 3. Centro de ayuda y soporte / comentarios

- **Centro de ayuda**: barra `.search-pill` arriba + tarjetas de categorías en grilla 2–3 columnas + artículos editoriales ([contenido-editorial.md](../04-contenedores-datos/contenido-editorial.md)).
- **Soporte / feedback**: modal o drawer con tipo de reporte (`Error`, `Sugerencia`, `Consulta`), `.textarea--auto`, captura opcional ([subida-archivos.md](../02-acciones-entradas/subida-archivos.md)) y confirmación inmediata con número de ticket (`--font-mono`).
