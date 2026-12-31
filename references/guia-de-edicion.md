# Guía para editar y ampliar esta skill

Usa esta guía **únicamente** cuando vayas a modificar o ampliar `antigravity-ui-design-system`.

## 1. Arquitectura (7 categorías · 41 guías + recursos y scripts)

| Carpeta | Contenido |
| :--- | :--- |
| `SKILL.md` | Frontmatter YAML, flujo de aplicación, índice compacto, identidad, anti-patrones y checklist. |
| `references/01-fundamentos/` | 9 archivos: colores/temas (**única fuente de `:root`**), tipografía, espaciado, elevación, animación, iconografía, guía de Material Symbols Outlined, catálogo de íconos no disponibles y voz. |
| `references/02-acciones-entradas/` | 6 archivos: botones, inputs, selectores, fechas, subida de archivos y validación. |
| `references/03-navegacion-estructura/` | 4 archivos: nav global, nav local, búsqueda/comandos y layouts responsive. |
| `references/04-contenedores-datos/` | 7 archivos: tarjetas, listas, tablas, gráficos, badges, editorial y multimedia. |
| `references/05-superposiciones-feedback/` | 4 archivos: modales/diálogos, tooltips/menús, alertas/notificaciones y estados. |
| `references/06-patrones-flujos/` | 6 archivos: auth, onboarding, dashboards, ajustes, comercio y colaboración. |
| `references/07-calidad-normas/` | 5 archivos: accesibilidad, i18n/RTL, impresión/exportación, rendimiento/bordes y arquitectura. |
| `references/pastilla-deslizante.md` | Componente táctil deslizable (CSS + JS) usando tokens unificados. |
| `references/guia-de-edicion.md` | Esta guía de mantenimiento. |
| `resources/icons/` | Colección local Material Symbols Outlined (`3,949` SVG canónicos, `30` extras legacy, índice JSON y catálogo por categorías en `catalogo/`). |
| `scripts/buscar-icono.py` | Buscador CLI de la colección local de íconos. |

## 2. Reglas de mantenimiento

1. **Fuente única de verdad**: solo `01-fundamentos/colores-temas.md` declara `:root`, `[data-theme="dark"]` y `[data-theme="light"]`.
2. **Sin variantes paralelas ni otros acentos**: **Azul** es el único acento interactivo; los demás colores son solo semánticos de estado.
3. **Paridad Oscuro / Claro**: todo nuevo token o componente debe tener alto contraste en ambos modos.
4. **Enlaces relativos válidos**: verificar siempre que cada `./` o `../` apunte a un archivo real.
5. **Archivos concisos**: mantener cada `.md` por debajo de ~500 líneas.
