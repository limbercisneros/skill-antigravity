# Guía de contribución

Gracias por contribuir a **antigravity-ui-design-system**. Esta guía define cómo proponer cambios, mantener la consistencia del sistema de diseño y verificar cada aporte antes de abrir un Pull Request.

## Qué puedes aportar

- Correcciones de errores tipográficos, ejemplos, contraste o enlaces rotos.
- Mejoras de claridad y accesibilidad en las guías de `references/`.
- Nuevos patrones, componentes o estados alineados con la identidad visual del sistema.
- Mejoras y mantenimiento en los scripts de `scripts/` o en la documentación de `resources/icons/`.

## Estructura del repositorio

| Ruta | Propósito |
| :--- | :--- |
| `SKILL.md` | Instrucciones principales, índice de referencias, contratos obligatorios, anti-patrones y checklist. |
| `AGENTS.md` | Referencia operativa compacta de estructura, invariantes y comandos de verificación. |
| `references/01-fundamentos/` – `07-calidad-normas/` | 41 guías organizadas en 7 categorías. `01-fundamentos/colores-temas.md` es la única fuente de `:root`. |
| `references/pastilla-deslizante.md` | Componente táctil deslizable (CSS + JS). |
| `references/guia-de-edicion.md` | Reglas de arquitectura y mantenimiento del contenido. |
| `resources/icons/` | Colección local Material Symbols Outlined (`3,949` SVG canónicos, `30` extras legacy, índice JSON y catálogo). |
| `scripts/buscar-icono.py` | Buscador CLI de la colección local de íconos. |
| `scripts/validar-skill.py` | Validador automático de estructura, frontmatter, enlaces, `:root`, scripts e índice JSON. |

## Flujo de trabajo

1. **Crea una rama desde `main`** con un nombre descriptivo:
   - `docs/corregir-contraste-tablas`
   - `feat/patron-estado-vacio`
   - `fix/enlace-catalogo-iconos`
2. **Mantén el cambio enfocado**: un Pull Request debe resolver un solo tema o corrección, sin modificar archivos ajenos al objetivo.
3. **Sigue las reglas del sistema** descritas en la siguiente sección y en [`references/guia-de-edicion.md`](./references/guia-de-edicion.md).
4. **Actualiza los índices si agregas o renombras archivos**: refleja cualquier nuevo documento en [`SKILL.md`](./SKILL.md) y en [`references/guia-de-edicion.md`](./references/guia-de-edicion.md) (y el conteo en [`README.md`](./README.md) si cambia).
5. **Ejecuta la validación local** antes de hacer commit.
6. **Abre un Pull Request** completando la [plantilla de PR](./.github/PULL_REQUEST_TEMPLATE.md).

## Reglas obligatorias

- **Fuente única de tokens**: declara `:root`, `[data-theme="dark"]` y `[data-theme="light"]` **únicamente** en [`references/01-fundamentos/colores-temas.md`](./references/01-fundamentos/colores-temas.md).
- **Acento único Azul**: no introduzcas otros colores de acento para marca o controles primarios. Los demás colores (`success`, `danger`, `warning`, `info`, `purple`, `neutral`) son exclusivamente semánticos de estado.
- **Paridad Oscuro / Claro**: todo nuevo token, ejemplo o componente debe funcionar con alto contraste en ambos modos (`[data-theme="dark"]` y `[data-theme="light"]`).
- **Contratos estructurales**: no alteres ni contradigas los cuatro contratos obligatorios de [`SKILL.md`](./SKILL.md) (cabecera de sidebar, botón de colapso, encabezados de sección y selector de tema de 3 íconos).
- **Enlaces relativos válidos**: usa rutas relativas (`./` o `../`) que apunten a archivos existentes.
- **Documentos concisos**: mantén cada archivo `.md` por debajo de `500` líneas.
- **Idioma y estilo**: redacta documentación, mensajes y commits en **español**, siguiendo [`references/01-fundamentos/voz-microcopy.md`](./references/01-fundamentos/voz-microcopy.md).
- **Íconos locales**: no edites ni renombres manualmente los archivos SVG de `resources/icons/material-symbols-outlined/` sin actualizar el índice JSON y el catálogo correspondiente.
- **Scripts sin dependencias externas**: los utilitarios en `scripts/` deben funcionar con la biblioteca estándar de Python 3.

## Convenciones de commits

Usa el formato [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/):

```text
<tipo>(<alcance opcional>): <descripción breve en imperativo>
```

Tipos recomendados:

- `feat:` nueva guía, patrón, componente o capacidad en scripts.
- `fix:` corrección de un error en documentación, CSS de ejemplo, enlaces o scripts.
- `docs:` mejoras de redacción, estructura o ejemplos sin cambiar reglas funcionales.
- `refactor:` reorganización interna sin cambiar el comportamiento ni las reglas del sistema.
- `chore:` mantenimiento general (metadatos, configuración, plantillas).
- `ci:` cambios en los flujos de GitHub Actions.

Ejemplos:

```text
docs(tablas): aclarar alineación numérica con tabular-nums
fix(scripts): manejar nombres con espacios en buscar-icono
feat(patrones): agregar guía de estados de error recuperables
```

## Validación local

Antes de enviar un PR, ejecuta:

```bash
python3 scripts/validar-skill.py
python3 scripts/buscar-icono.py settings
```

El validador comprueba:

- Existencia de archivos principales del repositorio.
- Frontmatter YAML básico (`name` y `description`) en `SKILL.md`.
- Enlaces relativos válidos en `SKILL.md`, `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, la plantilla de PR, `references/` y `resources/icons/catalogo/`.
- Ausencia de declaraciones `:root {` fuera de `references/01-fundamentos/colores-temas.md` (excepto el override `@media print` en `impresion-exportacion.md`).
- Límite de `500` líneas en los documentos principales y guías.
- Sintaxis Python de todos los scripts en `scripts/`.
- Coincidencia entre `resources/icons/material-symbols-outlined-index.json` y los SVG locales.

Estas mismas verificaciones se ejecutan automáticamente en GitHub Actions en cada Pull Request.

## Reportar errores o proponer mejoras

Usa las plantillas de issues disponibles en `.github/ISSUE_TEMPLATE/`:

- **Reporte de error** para enlaces rotos, contradicciones entre guías, problemas de contraste o fallos en scripts.
- **Propuesta de mejora** para nuevos componentes, patrones o ampliaciones del sistema.
- **Mejora de documentación** para ajustes de redacción, ejemplos o clarificaciones.

## Licencia

Al enviar una contribución, aceptas que se publique bajo la [licencia MIT](./LICENSE) del repositorio.
