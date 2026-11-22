# Atajos de Firefox

## Versión, paquete y configuración

La instalación auditada es **Firefox 157.0.1**, paquete Arch Linux
`firefox 157.0.1-1`, instalado mediante pacman. El binario es
`/usr/bin/firefox` y la instalación está en `/usr/lib/firefox`.

La sesión actual expone `XDG_SESSION_TYPE=wayland` y
`XDG_CURRENT_DESKTOP=Hyprland`. Firefox no se inició durante la auditoría, por
lo que no se confirmó si una ejecución concreta utiliza Wayland nativo o
XWayland.

`profiles.ini` e `installs.ini` seleccionan `bbgyb4rl.default-release` para la
instalación registrada. También existen `fm1fdzcv.default`,
`nlddsn5f.default-release` y `bbgyb4rl.default-release-respaldo`. El perfil
seleccionado por los archivos de instalación no equivale a un perfil observado
en ejecución.

La configuración relevante del perfil seleccionado contiene:

- `browser.ml.chat.shortcuts = false`: desactiva los atajos del chat integrado.
- `browser.download.useDownloadDir = false`: las descargas pueden solicitar
  ubicación.
- `toolkit.legacyUserProfileCustomizations.stylesheets = true`.
- `chrome/userContent.css`, que solo ajusta el ancho visual de ChatGPT, Claude,
  NotebookLM y Gemini.

No se encontraron `user.js`, `userChrome.css`, políticas, autoconfiguración ni
scripts de usuario relacionados con atajos.

## Leyenda de teclas

| Notación | Significado |
|---|---|
| `CTRL`, `ALT`, `SHIFT` | Teclas modificadoras en Linux. |
| `SUPER` | Tecla Meta/Super gestionada por Hyprland. |
| `PAGE UP`, `PAGE DOWN` | Teclas de página. |
| `CTRL + 1…8` | Selección directa de pestaña; no incluye `SHIFT`. |

Los atajos oficiales dependen de Linux y de la distribución del teclado. La
fuente principal es la [referencia de atajos de Firefox](https://support.mozilla.org/en-US/kb/keyboard-shortcuts-perform-firefox-tasks-quickly).

Los estados **Declarado** y **Configurado** se basan en documentación o
manifiestos. Ningún atajo se marca como probado: Firefox no se inició.

## Atajos esenciales

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + L` / `F6` / `ALT + D` | Enfocar barra de direcciones | Firefox | Ventana principal | Declarado; pendiente de prueba | También permite iniciar búsquedas. |
| `CTRL + T` | Nueva pestaña | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + W` | Cerrar pestaña | Firefox | Pestaña activa | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + T` | Reabrir pestaña cerrada | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + TAB` | Cambiar de pestaña | Firefox | Ventana principal | Declarado; pendiente de prueba | Depende de la opción de ciclo reciente. |
| `CTRL + F` | Buscar en la página | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + J` | Abrir descargas | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + D` | Añadir marcador | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + +` / `CTRL + -` / `CTRL + 0` | Aumentar, reducir o restablecer zoom | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + I` / `F12` | Abrir DevTools | Firefox | Ventana principal | Declarado; pendiente de prueba | |

## Pestañas y ventanas

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + N` | Nueva ventana | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + N` | Nueva ventana privada | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + W` | Cerrar ventana | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + 1` … `CTRL + 8` | Ir a pestaña 1…8 | Firefox | Barra de pestañas | Declarado; pendiente de prueba | La documentación oficial no añade `SHIFT`. |
| `CTRL + 9` | Ir a la última pestaña | Firefox | Barra de pestañas | Declarado; pendiente de prueba | |
| `CTRL + PAGE UP/DOWN` | Pestaña anterior/siguiente | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + PAGE UP/DOWN` | Mover pestaña | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + T` | Reabrir pestaña o ventana | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + M` | Silenciar o activar audio | Firefox | Pestaña con audio | Declarado; pendiente de prueba | |

## Navegación y barra de direcciones

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `ALT + LEFT` / `ALT + RIGHT` | Atrás/adelante | Firefox | Página activa | Declarado; pendiente de prueba | `ALT + TAB` global pertenece a Hyprland. |
| `CTRL + [` / `CTRL + ]` | Atrás/adelante | Firefox | Página activa | Declarado; pendiente de prueba | |
| `F5` / `CTRL + R` | Recargar | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + F5` / `CTRL + SHIFT + R` | Recargar ignorando caché | Firefox | Página activa | Declarado; pendiente de prueba | |
| `ESC` | Detener carga o cerrar búsqueda | Firefox | Página o barra de búsqueda | Declarado; pendiente de prueba | |
| `CTRL + K` / `CTRL + E` | Buscar desde la barra | Firefox | Barra de direcciones | Declarado; pendiente de prueba | `CTRL + K` cambia según el foco. |
| `ALT + ENTER` | Abrir dirección en pestaña nueva | Firefox | Barra de direcciones | Declarado; pendiente de prueba | |
| `SHIFT + ENTER` | Abrir dirección en ventana nueva | Firefox | Barra de direcciones | Declarado; pendiente de prueba | |

## Búsqueda y selección

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + F` | Buscar en página | Firefox | Página activa | Declarado; pendiente de prueba | |
| `F3` / `CTRL + G` | Siguiente coincidencia | Firefox | Barra de búsqueda | Declarado; pendiente de prueba | |
| `SHIFT + F3` / `CTRL + SHIFT + G` | Coincidencia anterior | Firefox | Barra de búsqueda | Declarado; pendiente de prueba | |
| `CTRL + A` | Seleccionar todo | Firefox | Campo o página enfocados | Declarado; pendiente de prueba | |
| `CTRL + C` / `CTRL + X` / `CTRL + V` | Copiar, cortar y pegar | Firefox | Campo editable o selección | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + V` | Pegar como texto plano | Firefox | Campo editable | Declarado; pendiente de prueba | |
| `CTRL + Z` / `CTRL + Y` | Deshacer/rehacer | Firefox | Campo editable | Declarado; pendiente de prueba | |

## Marcadores, historial y descargas

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + D` | Añadir marcador | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + D` | Añadir todas las pestañas a marcadores | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + B` | Panel lateral de marcadores | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + B` | Mostrar/ocultar barra de marcadores | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + O` | Biblioteca de marcadores | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + H` | Panel lateral del historial | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + H` | Biblioteca del historial | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + DELETE` | Limpiar historial reciente | Firefox | Ventana principal | Declarado; pendiente de prueba | Acción destructiva sobre historial. |
| `CTRL + J` | Abrir descargas | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + S` | Guardar página | Firefox | Página activa | Declarado; pendiente de prueba | Con `browser.download.useDownloadDir=false` puede solicitar destino. |
| `CTRL + O` | Abrir archivo | Firefox | Ventana principal | Declarado; pendiente de prueba | |

## Zoom y modo lector

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + +` | Aumentar zoom | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + -` | Reducir zoom | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + 0` | Restablecer zoom | Firefox | Página activa | Declarado; pendiente de prueba | |
| `CTRL + ALT + R` | Activar modo lector | Firefox | Página compatible | Declarado; pendiente de prueba | |
| `F7` | Navegación con cursor | Firefox | Página activa | Declarado; pendiente de prueba | |
| `F11` | Pantalla completa | Firefox | Ventana principal | Declarado; pendiente de prueba | |

## Visualizador PDF integrado

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `N` / `J` / `RIGHT` | Página siguiente | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |
| `P` / `K` / `LEFT` | Página anterior | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |
| `CTRL + +` / `CTRL + -` / `CTRL + 0` | Zoom | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |
| `R` / `SHIFT + R` | Rotar documento | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |
| `CTRL + ALT + P` | Modo presentación | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |
| `S` / `H` | Herramienta de selección/mano | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |
| `CTRL + ALT + G` | Enfocar número de página | Firefox PDF Viewer | PDF enfocado | Declarado; pendiente de prueba | |

## Herramientas de desarrollo

La referencia oficial de [Firefox DevTools](https://firefox-source-docs.mozilla.org/devtools-user/keyboard_shortcuts/index.html)
documenta estos atajos para Linux:

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `F12` / `CTRL + SHIFT + I` | Abrir/cerrar DevTools | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + K` | Consola web | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + C` | Selector de elementos | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + E` | Monitor de red | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + M` | Vista adaptable | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + J` | Consola del navegador | Firefox | Ventana principal | Declarado; pendiente de prueba | |
| `SHIFT + F7` | Editor de estilos | DevTools | DevTools | Declarado; pendiente de prueba | |
| `SHIFT + F5` | Profiler | DevTools | DevTools | Declarado; pendiente de prueba | |
| `SHIFT + F9` | Inspector de almacenamiento | DevTools | DevTools | Declarado; pendiente de prueba | |
| `CTRL + SHIFT + Z` | Depurador | DevTools | DevTools | Declarado; pendiente de prueba | |

## Capturas de pantalla

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + SHIFT + S` | Capturar la página | Firefox | Página activa | Declarado; pendiente de prueba | Es distinto de `SUPER + SHIFT + S` de Hyprland. |

## Extensiones con atajos

Los siguientes valores proceden de los manifiestos XPI del perfil seleccionado.
Son atajos **declarados**, no confirmaciones de que Firefox los haya asignado
efectivamente. Firefox permite gestionar atajos de extensiones desde
`about:addons`; MDN documenta que una combinación ya utilizada por Firefox u
otra extensión no puede sobrescribirse ([API `commands`](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/commands)).

### Raindrop.io 6.6.91

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `ALT + X` | Guardar página o selección | Extensión | Página activa | Declarado; no probado | El manifiesto usa `save_page`. |
| `CTRL + PERIOD` | Abrir panel lateral | Extensión | Ventana principal | Declarado; no probado | El manifiesto usa `_execute_sidebar_action`. |

También declara acciones sin atajo: acción de barra y abrir la aplicación web.

### To Google Translate 4.3.1

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + SHIFT + 1` | Traducir selección | Extensión | Texto seleccionado | Declarado; no probado | |
| `CTRL + SHIFT + 2` | Lectura de la selección | Extensión | Texto seleccionado | Declarado; no probado | |
| `CTRL + SHIFT + 3` | Traducir página | Extensión | Página activa | Declarado; no probado | |

Estos atajos **no coinciden** con la selección directa oficial de pestañas, que
usa `CTRL + 1…8` sin `SHIFT`. Por tanto, la auditoría anterior no debe
clasificarlos como conflicto demostrado.

### Bitwarden Password Manager 2026.10.1

| Atajo | Función | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|
| `CTRL + SHIFT + U` | Abrir popup | Extensión | Ventana principal | Declarado; no probado | Es la variante Linux del manifiesto. |
| `ALT + SHIFT + U` | Abrir panel lateral | Extensión | Ventana principal | Declarado; no probado | Es la variante Linux del manifiesto. |
| `CTRL + SHIFT + L` | Autocompletar inicio de sesión | Extensión | Campo de credenciales | Declarado; no probado | |
| `CTRL + SHIFT + 9` | Generar contraseña | Extensión | Campo compatible | Declarado; no probado | |

Bitwarden también declara autocompletado de tarjetas, identidades y bloqueo de
bóveda sin atajo sugerido.

### Otras extensiones

AdBlocker Ultimate, Better Lyrics, Ground News Bias Checker, LingQ Importer,
Self-titled, uBlock Origin y las extensiones integradas revisadas no declaran
combinaciones relevantes en sus manifiestos. Esto no excluye comandos accesibles
desde menús o atajos que el usuario pudiera asignar posteriormente.

## Personalizaciones

No se encontraron personalizaciones de atajos mediante:

- `user.js`;
- `userChrome.css`;
- scripts `.uc.js`;
- políticas o autoconfiguración;
- preferencias persistidas de comandos personalizados.

Firefox dispone de `about:keyboard` desde la versión 147 para personalizar
atajos del navegador. Esa página no fue abierta y no se modificó, por lo que no
se puede confirmar si contiene cambios interactivos. La documentación oficial
describe este mecanismo como experimental ([personalización de atajos](https://support.mozilla.org/en-US/kb/customize-keyboard-shortcuts-firefox)).

## Conflictos y particularidades

### Confirmados por las fuentes

- `CTRL + 1…8` es el atajo oficial de Firefox para seleccionar pestañas.
- To Google Translate declara `CTRL + SHIFT + 1…3`; la diferencia de `SHIFT`
  evita afirmar un conflicto con la selección de pestañas.
- Firefox usa `CTRL + SHIFT + S` para captura, mientras Hyprland usa
  `SUPER + SHIFT + S`; no es una colisión exacta.
- `SUPER + E` pertenece a Hyprland y abre Yazi, no Firefox.
- `ALT + TAB` pertenece al conmutador global de Hyprland; no es un atajo propio
  de Firefox.

### No comprobados funcionalmente

- Si los atajos declarados por las extensiones están efectivamente asignados en
  la sesión.
- Si `about:keyboard` contiene cambios no reflejados en archivos simples.
- Qué perfil se utilizaría al iniciar Firefox actualmente.
- Si la ejecución usa Wayland nativo o XWayland.
- El comportamiento real de PDF Viewer, DevTools, capturas y extensiones.

## Funciones sin atajo asignado

- Acciones adicionales de Raindrop.io.
- Autocompletado de tarjetas e identidades de Bitwarden.
- Bloqueo de bóveda de Bitwarden.
- Comandos de extensiones que solo aparecen en menús o botones.
- Personalizaciones futuras mediante `about:keyboard`.

## Limitaciones de verificación y fuentes

- Firefox no fue iniciado ni cerrado durante la auditoría.
- No se inspeccionaron contraseñas, cookies, historial, tokens ni bases de datos
  de navegación.
- Los atajos predeterminados se contrastaron con la documentación oficial, pero
  no se ejecutaron interactivamente.
- Los comandos de extensiones proceden de manifiestos locales; su asignación
  efectiva requiere la interfaz de Firefox.
- La instalación está bajo Wayland, pero el backend de Firefox no se observó en
  ejecución.

Referencias principales:

- [Atajos de Firefox](https://support.mozilla.org/en-US/kb/keyboard-shortcuts-perform-firefox-tasks-quickly)
- [Personalización de atajos](https://support.mozilla.org/en-US/kb/customize-keyboard-shortcuts-firefox)
- [Atajos de DevTools](https://firefox-source-docs.mozilla.org/devtools-user/keyboard_shortcuts/index.html)
- [API de comandos de extensiones](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/commands)
- [Índice de atajos](README.md)
- [Arch Linux](../05-arch-linux.md)
