# Pastilla Deslizante Interactiva (CSS + JS)

Especificación de la **pastilla deslizante con marco sobresalido y arrastre táctil** para barras de navegación flotantes o controles segmentados interactivos. Usa exclusivamente los tokens unificados de [colores-temas.md](./01-fundamentos/colores-temas.md) (funciona en **modo oscuro** y **modo claro** de alto contraste).

## 1. Principios clave

1. **Indicador sobresalido**: `.btn-on` es un `<div>` absoluto (`top: -10%`, `height: 119%` / `119.4%` en nav), sin relleno (`transparent`), borde `2px solid var(--border-active)` y sombra `var(--shadow-indicator)`.
2. **Radios**: en nav pill, el track `.nav-btns` usa `var(--radius-nav)` (`28px`) y su indicador `.btn-on.nav-on` usa `var(--radius-nav-indicator)` (`35px`). En segmentados compactos ambos usan `var(--radius-segment)` (`18px`).
3. **Sin zoom por `:hover`**: solo se agranda y aclara el botón activo (`.on`) o el que queda bajo el dedo/cursor durante el arrastre (`.arrastrando .activo-arrastre`).
4. **Apagado del previo al arrastrar**: mientras tiene `.arrastrando`, el `.on` original vuelve a `scale(1)`, `color: var(--fg-muted)` y `font-weight: 400`.
5. **Arrastre robusto móvil + escritorio**: clamp horizontal, prevención de doble disparo táctil (`500ms`), omisión de click fantasma (`400ms`), `touch-action: pan-y` y `ResizeObserver`.

## 2. HTML mínimo

```html
<!-- Barra de navegación flotante -->
<nav class="nav-float" aria-label="Navegación principal">
  <div class="nav-btns">
    <div class="btn-on nav-on" aria-hidden="true"></div>
    <button id="btn-nav-1" class="btn-nav on" type="button" onclick="setVista('inicio')">Inicio</button>
    <button id="btn-nav-2" class="btn-nav" type="button" onclick="setVista('datos')">Datos</button>
    <button id="btn-nav-3" class="btn-nav" type="button" onclick="setVista('ajustes')">Ajustes</button>
  </div>
</nav>

<!-- Control segmentado compacto -->
<div class="seg-btns">
  <div class="btn-on" aria-hidden="true"></div>
  <button id="btn-seg-1" class="btn-seg on" type="button" onclick="setModo('a')">Opción A</button>
  <button id="btn-seg-2" class="btn-seg" type="button" onclick="setModo('b')">Opción B</button>
</div>
```

## 3. CSS unificado (dark y light)

```css
.nav-float {
  position: fixed;
  left: 0;
  right: 0;
  bottom: max(16px, env(safe-area-inset-bottom));
  display: grid;
  place-items: center;
  z-index: var(--z-nav);
  pointer-events: none;
}

.nav-btns,
.seg-btns {
  position: relative;
  display: grid;
  padding: 0;
  gap: 0;
  touch-action: pan-y;
  -webkit-user-select: none;
  user-select: none;
  pointer-events: auto;
}

.nav-btns {
  grid-template-columns: repeat(3, 1fr);
  border-radius: var(--radius-nav);
  background: var(--surface-overlay);
  backdrop-filter: var(--blur-overlay);
  -webkit-backdrop-filter: var(--blur-overlay);
  border: 1px solid var(--border-strong);
  box-shadow: var(--shadow-popover);
}

.seg-btns {
  grid-template-columns: 1fr 1fr;
  border-radius: var(--radius-segment);
  background: var(--surface-control);
  border: 1px solid var(--border);
}

.btn-nav,
.btn-seg {
  position: relative;
  z-index: 2;
  font-family: inherit;
  font-weight: 400;
  color: var(--fg-muted);
  background: transparent;
  border: 1px solid transparent;
  cursor: pointer;
  user-select: none;
  transition: color var(--dur-fast) var(--ease-ui),
              transform var(--dur-fast) var(--ease-ui);
}

.btn-nav { font-size: 11px; padding: 10px 14px; border-radius: var(--radius-nav); }
.btn-seg { font-size: 12px; padding: 6px 10px; border-radius: var(--radius-segment); }

.btn-on {
  position: absolute;
  z-index: 1;
  top: -10%;
  left: 0;
  height: 119%;
  border-radius: var(--radius-segment);
  background: transparent;
  border: 2px solid var(--border-active);
  box-shadow: var(--shadow-indicator);
  transform: scale(1.1);
  pointer-events: none;
  transition: transform var(--dur-slider) var(--ease-ui),
              width var(--dur-slider) var(--ease-ui);
}

.btn-on.nav-on {
  height: 119.4%;
  border-radius: var(--radius-nav-indicator);
}

.nav-btns.arrastrando .btn-nav.on,
.seg-btns.arrastrando .btn-seg.on {
  color: var(--fg-muted);
  transform: scale(1);
  font-weight: 400;
}

.btn-nav.on,
.nav-btns.arrastrando .btn-nav.activo-arrastre {
  color: var(--fg);
  font-weight: 600;
  transform: scale(1.22);
}

.btn-seg.on,
.seg-btns.arrastrando .btn-seg.activo-arrastre {
  color: var(--fg);
  font-weight: 600;
  transform: scale(1.16);
}

.btn-nav:focus-visible,
.btn-seg:focus-visible {
  outline: 2px solid var(--accent-hover);
  outline-offset: 2px;
}

@media (hover: hover) {
  .nav-btns:not(.arrastrando) .btn-nav:not(.on):hover,
  .seg-btns:not(.arrastrando) .btn-seg:not(.on):hover {
    color: var(--fg-secondary);
  }
}
```

## 4. JavaScript (`crearSliderBotones`)

```js
function crearSliderBotones(
  selectorContenedor,
  selectorBotones,
  selectorIndicador,
  idBotonInicial,
  escalaNormal = 1.08,
  escalaPresionado = 1.2
) {
  const contenedor = document.querySelector(selectorContenedor);
  if (!contenedor) return;

  const indicador = contenedor.querySelector(selectorIndicador);
  const botones = contenedor.querySelectorAll(selectorBotones);
  if (!indicador || botones.length === 0) return;

  let botonActivoActual = null;
  let botonInicialArrastre = null;
  let arrastrando = false;
  let seMovio = false;
  let omitirProximoClick = null;
  let timerOmitirClick = null;
  let ultimoEventoTactil = 0;

  const limpiarOmitirClick = () => {
    omitirProximoClick = null;
    if (timerOmitirClick) {
      clearTimeout(timerOmitirClick);
      timerOmitirClick = null;
    }
  };

  contenedor.addEventListener('click', (e) => {
    const boton = e.target.closest(selectorBotones);
    if (boton && boton === omitirProximoClick) {
      e.stopPropagation();
      e.preventDefault();
      limpiarOmitirClick();
    }
  }, true);

  const moverIndicadorA = (boton, escala = escalaNormal) => {
    if (!boton) return;
    indicador.style.width = `${boton.offsetWidth}px`;
    indicador.style.transform = `translateX(${boton.offsetLeft}px) scale(${escala})`;
  };

  const resaltarBotonArrastre = (boton) => {
    botones.forEach((b) => b.classList.toggle('activo-arrastre', b === boton));
  };

  const limpiarArrastre = () => {
    contenedor.classList.remove('arrastrando');
    botones.forEach((b) => b.classList.remove('activo-arrastre'));
  };

  const primerBoton = contenedor.querySelector(idBotonInicial) || botones[0];
  if (primerBoton) {
    botonActivoActual = primerBoton;
    requestAnimationFrame(() => moverIndicadorA(primerBoton));
  }

  const actualizarIndicador = () => {
    if (botonActivoActual && !arrastrando) moverIndicadorA(botonActivoActual);
  };

  window.addEventListener('resize', actualizarIndicador);
  window.addEventListener('load', actualizarIndicador);
  if (window.ResizeObserver) {
    const observer = new ResizeObserver(actualizarIndicador);
    botones.forEach((b) => observer.observe(b));
  }

  botones.forEach((boton) => {
    boton.addEventListener('click', () => {
      botonActivoActual = boton;
      moverIndicadorA(boton, escalaNormal);
    });

    const iniciarArrastre = (e) => {
      if (e.type === 'touchstart') {
        ultimoEventoTactil = Date.now();
      } else if (e.type === 'mousedown') {
        if (e.button !== 0 || Date.now() - ultimoEventoTactil < 500) return;
      }
      limpiarOmitirClick();
      arrastrando = true;
      seMovio = false;
      botonInicialArrastre = boton;
      botonActivoActual = boton;
      contenedor.classList.add('arrastrando');
      resaltarBotonArrastre(boton);
      moverIndicadorA(boton, escalaPresionado);
    };

    boton.addEventListener('mousedown', iniciarArrastre);
    boton.addEventListener('touchstart', iniciarArrastre, { passive: true });
  });

  const obtenerBotonPorPosicion = (clientX) => {
    const rect = contenedor.getBoundingClientRect();
    const minX = botones[0].offsetLeft;
    const ultimo = botones[botones.length - 1];
    const maxX = ultimo.offsetLeft + ultimo.offsetWidth - 1;
    const x = Math.min(Math.max(clientX - rect.left, minX), maxX);
    for (const boton of botones) {
      if (x >= boton.offsetLeft && x <= boton.offsetLeft + boton.offsetWidth) return boton;
    }
    return null;
  };

  const manejarMovimiento = (clientX) => {
    if (!arrastrando) return;
    const boton = obtenerBotonPorPosicion(clientX);
    if (!boton || boton === botonActivoActual) return;
    seMovio = true;
    botonActivoActual = boton;
    resaltarBotonArrastre(boton);
    moverIndicadorA(boton, escalaPresionado);
  };

  const finalizarArrastre = () => {
    if (!arrastrando) return;
    arrastrando = false;
    const boton = botonActivoActual;
    const cambioDeBoton = seMovio && boton && boton !== botonInicialArrastre;
    if (boton) {
      moverIndicadorA(boton, escalaNormal);
      if (cambioDeBoton || !boton.classList.contains('on')) {
        if (typeof boton.onclick === 'function') {
          boton.onclick();
        } else {
          boton.click();
        }
        omitirProximoClick = boton;
        timerOmitirClick = setTimeout(limpiarOmitirClick, 400);
      }
    }
    limpiarArrastre();
    botonInicialArrastre = null;
    seMovio = false;
  };

  const cancelarArrastre = () => {
    if (!arrastrando) return;
    arrastrando = false;
    const botonOn = contenedor.querySelector('.on') || botonActivoActual;
    if (botonOn) {
      botonActivoActual = botonOn;
      moverIndicadorA(botonOn, escalaNormal);
    }
    limpiarArrastre();
    botonInicialArrastre = null;
    seMovio = false;
  };

  window.addEventListener('mousemove', (e) => manejarMovimiento(e.clientX));
  window.addEventListener('touchmove', (e) => {
    if (e.touches.length > 0) manejarMovimiento(e.touches[0].clientX);
  }, { passive: true });
  window.addEventListener('mouseup', finalizarArrastre);
  window.addEventListener('touchend', () => { ultimoEventoTactil = Date.now(); finalizarArrastre(); });
  window.addEventListener('touchcancel', () => { ultimoEventoTactil = Date.now(); cancelarArrastre(); });
  window.addEventListener('blur', cancelarArrastre);
}

crearSliderBotones('.seg-btns', '.btn-seg', '.btn-on', '#btn-seg-1', 1.08, 1.2);
crearSliderBotones('.nav-btns', '.btn-nav', '.btn-on', '#btn-nav-1', 1.08, 1.2);
```

> **React/Next/Vue**: limpiar los listeners globales de `window` y ejecutar `observer.disconnect()` al desmontar el componente.
