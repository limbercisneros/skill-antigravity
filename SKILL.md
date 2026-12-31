---
name: antigravity-ui-design-system
description: >-
  Sistema de diseño UX/UI unificado de alto contraste (Strong) inspirado en
  Google Antigravity Desktop, con modo oscuro ([data-theme="dark"]) y modo claro
  ([data-theme="light"]), acento único Azul y colores semánticos dedicados para
  cada estado (éxito, error, advertencia, info, violeta/IA y neutro). Úsala
  siempre que el usuario pida diseñar, maquetar, estilizar o rediseñar
  interfaces web o de escritorio limpias y de alto contraste, respetando sus
  patrones obligatorios de sidebar header, colapso, encabezados de sección y
  selector de tema. No la uses cuando el proyecto ya imponga otra guía de
  marca estricta (salvo que el usuario pida migrarla).
---

# Sistema de Diseño Unificado (Alto Contraste · Acento Azul)

Un solo lenguaje visual — **acento único: Azul.** **Dos modos oficiales de alto contraste:** Oscuro (`[data-theme="dark"]`, por defecto) y Claro (`[data-theme="light"]`).

> **Regla rectora**: aplica exactamente los patrones especificados en esta skill y sus referencias. **No inventes** variantes estructurales distintas cuando ya exista un patrón definido (en especial: cabecera de sidebar, botón de colapso, encabezados de sección y selector de tema).

## 1. Flujo de ejecución

1. **Inspecciona el proyecto**: detecta el stack (CSS puro, Tailwind, React/Next.js, etc.) y reutiliza su arquitectura sin romper estilos existentes.
2. **Carga los tokens primero**: usa [colores-temas.md](./references/01-fundamentos/colores-temas.md) como única fuente de variables (`:root`, `[data-theme="dark"]`, `[data-theme="light"]`). Nunca redefinas `:root` en otro archivo.
3. **Consulta solo las referencias necesarias para la tarea**:
   - **1. Fundamentos y tokens**: [colores-temas.md](./references/01-fundamentos/colores-temas.md) · [tipografia.md](./references/01-fundamentos/tipografia.md) · [espaciado-cuadricula.md](./references/01-fundamentos/espaciado-cuadricula.md) · [elevacion-superficies.md](./references/01-fundamentos/elevacion-superficies.md) · [animacion-movimiento.md](./references/01-fundamentos/animacion-movimiento.md) · [iconografia-ilustracion.md](./references/01-fundamentos/iconografia-ilustracion.md) · [material-symbols-outlined.md](./references/01-fundamentos/material-symbols-outlined.md) · [catalogo-iconos-no-disponibles.md](./references/01-fundamentos/catalogo-iconos-no-disponibles.md) · [voz-microcopy.md](./references/01-fundamentos/voz-microcopy.md)
   - **2. Acciones y entradas**: [botones.md](./references/02-acciones-entradas/botones.md) · [inputs-texto.md](./references/02-acciones-entradas/inputs-texto.md) · [selectores-opciones.md](./references/02-acciones-entradas/selectores-opciones.md) · [fechas-horarios.md](./references/02-acciones-entradas/fechas-horarios.md) · [subida-archivos.md](./references/02-acciones-entradas/subida-archivos.md) · [validacion-formularios.md](./references/02-acciones-entradas/validacion-formularios.md)
   - **3. Navegación y estructura**: [navegacion-global.md](./references/03-navegacion-estructura/navegacion-global.md) · [navegacion-local.md](./references/03-navegacion-estructura/navegacion-local.md) · [busqueda-comandos.md](./references/03-navegacion-estructura/busqueda-comandos.md) · [layouts-responsive.md](./references/03-navegacion-estructura/layouts-responsive.md)
   - **4. Contenedores y datos**: [tarjetas-paneles.md](./references/04-contenedores-datos/tarjetas-paneles.md) · [listas-colecciones.md](./references/04-contenedores-datos/listas-colecciones.md) · [tablas.md](./references/04-contenedores-datos/tablas.md) · [graficos-visualizacion.md](./references/04-contenedores-datos/graficos-visualizacion.md) · [badges-etiquetas.md](./references/04-contenedores-datos/badges-etiquetas.md) · [contenido-editorial.md](./references/04-contenedores-datos/contenido-editorial.md) · [multimedia.md](./references/04-contenedores-datos/multimedia.md)
   - **5. Superposiciones y retroalimentación**: [modales-dialogos.md](./references/05-superposiciones-feedback/modales-dialogos.md) · [tooltips-menus.md](./references/05-superposiciones-feedback/tooltips-menus.md) · [alertas-notificaciones.md](./references/05-superposiciones-feedback/alertas-notificaciones.md) · [estados-interfaz.md](./references/05-superposiciones-feedback/estados-interfaz.md)
   - **6. Patrones de vistas y flujos**: [autenticacion-seguridad.md](./references/06-patrones-flujos/autenticacion-seguridad.md) · [onboarding-ayuda.md](./references/06-patrones-flujos/onboarding-ayuda.md) · [dashboards-analitica.md](./references/06-patrones-flujos/dashboards-analitica.md) · [configuracion-ajustes.md](./references/06-patrones-flujos/configuracion-ajustes.md) · [comercio-transacciones.md](./references/06-patrones-flujos/comercio-transacciones.md) · [colaboracion-social.md](./references/06-patrones-flujos/colaboracion-social.md)
   - **7. Calidad, normas y casos borde**: [accesibilidad.md](./references/07-calidad-normas/accesibilidad.md) · [internacionalizacion.md](./references/07-calidad-normas/internacionalizacion.md) · [impresion-exportacion.md](./references/07-calidad-normas/impresion-exportacion.md) · [rendimiento-estados-borde.md](./references/07-calidad-normas/rendimiento-estados-borde.md) · [arquitectura-codigo.md](./references/07-calidad-normas/arquitectura-codigo.md)
   - **Complementos**: [pastilla-deslizante.md](./references/pastilla-deslizante.md) (control deslizable táctil CSS + JS) · [Catálogo de íconos (3,949 SVG)](./resources/icons/catalogo/README.md) · [buscar-icono.py](./scripts/buscar-icono.py) · *solo al editar la skill:* [guia-de-edicion.md](./references/guia-de-edicion.md)
4. **Implementa** reutilizando tokens y contemplando todos los estados (`hover`, `active`, `focus-visible`, `disabled`, `loading`).
5. **Verifica** el checklist de la sección 5 antes de entregar.

## 2. Identidad del sistema

- **Capas limpias de escritorio**: sidebar (`--sidebar`) separado de `--bg` por escalón de luminancia; tarjetas sólidas (`--card`) con borde `1px solid var(--border-card)` de alto contraste.
- **Un solo acento interactivo (`--accent` Azul)**: primarios, enlaces, toggles ON, sliders, tabs activas y foco.
- **Estados semánticos dedicados**: `success` (verde), `danger` (rojo), `warning` (amarillo precaución), `info` (cian), `purple` (violeta/IA) y `neutral` (pizarra).
- **Blur selectivo**: únicamente en nav flotante (`--surface-overlay`) y `--backdrop` de modales/drawers.
- **Tipografía**: `Inter` (`400–700`) + `JetBrains Mono` (`400–600`) + `tabular-nums` en cifras dinámicas.

## 3. Reglas obligatorias de navegación y tema (no improvisar)

Aplica estos cuatro contratos estructurales cada vez que la interfaz incluya sidebar o selección de tema:

1. **Cabecera de sidebar (`sidebar header`)**: siempre en una sola fila superior dentro de `--sidebar`, con la identidad de marca a la izquierda (isotipo compacto + nombre en una línea truncable) y el botón de colapso a la derecha. Sin subtítulos, avatares, badges ni acciones extra en esa fila. Especificación completa en [navegacion-global.md](./references/03-navegacion-estructura/navegacion-global.md).
2. **Botón para contraer/ocultar el sidebar (`collapse toggle / menu fold`)**: obligatorio en todo sidebar. Ícono lineal de barras horizontales alineadas a la izquierda con chevrón direccional (`<` al contraer, `>` al expandir), `aria-expanded`, `aria-controls` y `aria-label` dinámico. Debe seguir visible y accesible al colapsar para permitir reabrir el panel.
3. **Encabezados de sección (`section label / nav group header`)**: obligatorios en todo sidebar para agrupar los enlaces que aparecen debajo. Texto corto en **mayúsculas**, tono tenue (`--fg-subtle`), tamaño micro (`10.5px–11px`), peso `600`, tracking abierto y no interactivo, agrupando cada bloque semánticamente. Prohibido listar enlaces planos sin encabezado de sección.
4. **Selector de tema**: si la interfaz ofrece cambio de tema, usa **siempre** la cápsula segmentada (`--radius-pill`) con borde `1px solid var(--border)` y exactamente 3 botones solo-ícono outline en este orden fijo: **Sistema (monitor) · Claro (sol) · Oscuro (luna)**. La opción activa lleva un indicador circular/píldora elevado (`--surface-control` + `1px solid var(--border-strong)`). En filas de ajustes o menús, muestra la etiqueta `Tema` a la izquierda y la cápsula a la derecha. Especificación completa en [selectores-opciones.md](./references/02-acciones-entradas/selectores-opciones.md).

## 4. Anti-patrones (prohibido)

- Usar otro color que no sea **azul** como acento de marca o botón primario.
- Hardcodear colores hex en componentes o implementar solo un modo (`dark` sin `light` o viceversa).
- Negro `#000000` plano sin capas ni bordes de alto contraste, o glows de neón decorativos.
- Omitir el botón de colapso (`collapse toggle / menu fold`) en un sidebar, o esconder el control para reabrirlo.
- Listar enlaces en un sidebar sin encabezados de sección en mayúsculas y tono tenue (`--fg-subtle`).
- Inventar una cabecera de sidebar con controles extra en lugar de `[isotipo + nombre] —— [botón colapsar]`.
- Reemplazar el selector de tema de cápsula de 3 íconos (`Sistema | Claro | Oscuro`) por un `<select>`, switch binario, texto largo o en otro orden.
- Radios en `%` para tarjetas o rectángulos altos (usar siempre `px`).
- Mezclar íconos rellenos con outline o omitir estados `hover`/`focus-visible`/`disabled`.
- Cifras dinámicas sin `tabular-nums` o `<select>` menor a `16px` en móvil.

## 5. Checklist de verificación antes de entregar

- [ ] ¿Están definidos `[data-theme="dark"]` y `[data-theme="light"]` con `color-scheme`, `box-sizing: border-box` y scrollbar adaptativo?
- [ ] ¿Usa azul como único acento interactivo y reserva verde/rojo/amarillo/cian/violeta/pizarra solo para estados semánticos?
- [ ] ¿Si hay sidebar, cumple la cabecera limpia `[isotipo + nombre] —— [collapse toggle / menu fold]` y permite contraer y expandir con `aria-expanded`?
- [ ] ¿Si hay sidebar, agrupa sus enlaces bajo encabezados de sección en mayúsculas y tono tenue (`--fg-subtle`)?
- [ ] ¿Si hay selector de tema, usa la cápsula de 3 íconos outline en orden fijo **Sistema (monitor) · Claro (sol) · Oscuro (luna)** con indicador activo elevado?
- [ ] ¿Cumple contraste WCAG AA/AAA en ambos modos (texto, bordes `1px`, `--accent-fg` sobre `--accent`)?
- [ ] ¿Usa `Inter`, `JetBrains Mono` para datos técnicos y `tabular-nums` en métricas/tablas?
- [ ] ¿Incluye `aria-label` en íconos, foco visible, `prefers-reduced-motion`, respeto a `--z-*` y adaptación móvil?
- [ ] ¿El microcopy sigue [voz-microcopy.md](./references/01-fundamentos/voz-microcopy.md) y contempla estados vacío/carga/error?
