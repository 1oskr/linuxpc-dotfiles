# Atajos de VS Code

## Versión, distribución y configuración

La instalación auditada es **Visual Studio Code 1.140.0**, paquete
`visual-studio-code-bin 1.140.0-1` de Arch Linux. La configuración de usuario
activa está en `~/.config/Code/User/settings.json`.

No existe un archivo de usuario `keybindings.json`. Por ello, no se encontraron
atajos personales, reglas de eliminación ni reemplazos escritos por el usuario.
Los espacios de trabajo inspeccionados utilizan el perfil predeterminado y no
se observaron archivos de perfiles de usuario adicionales.

La configuración relevante incluye compilación automática de LaTeX al guardar,
Zathura como visor PDF externo, SyncTeX mediante `zathura` y `code -r -g`,
fuentes Google Sans Code, minimapa desactivado y confirmación de borrado del
explorador desactivada.

Los estados de esta página describen configuración declarada. Ninguna entrada
se marca como probada mediante interacción con VS Code.

## Leyenda de teclas y secuencias

| Notación | Significado |
|---|---|
| `CTRL`, `ALT`, `SHIFT` | Teclas modificadoras en Linux. |
| `SUPER` | Tecla Meta/Super del entorno gráfico; no es el modificador principal de VS Code. |
| `CTRL + K`, `CTRL + S` | *Chord*: pulsar la primera combinación y después la segunda. |
| `when` | Condición de contexto que debe ser verdadera para activar el atajo. |

Los atajos predeterminados dependen de la distribución del teclado. La
referencia oficial de Linux está disponible en la
[tabla de atajos predeterminados](https://code.visualstudio.com/docs/reference/default-keybindings).

## Atajos esenciales

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + SHIFT + P` / `F1` | Abrir la paleta de comandos | `workbench.action.showCommands` | Predeterminado | General | Configurado; pendiente de prueba | Punto de entrada para comandos sin atajo. |
| `CTRL + P` | Abrir archivo rápidamente | `workbench.action.quickOpen` | Predeterminado | General | Configurado; pendiente de prueba | Útil para proyectos con muchos archivos. |
| `CTRL + W` | Cerrar editor | `workbench.action.closeActiveEditor` | Predeterminado | Editor | Configurado; pendiente de prueba | No cierra necesariamente la ventana. |
| `CTRL + K`, `CTRL + S` | Abrir atajos de teclado | `workbench.action.openGlobalKeybindings` | Predeterminado | General | Configurado; pendiente de prueba | Permite revisar los atajos efectivos desde VS Code. |
| `CTRL + F` | Buscar en el archivo | `actions.find` | Predeterminado | Editor | Configurado; pendiente de prueba | `CTRL + H` abre reemplazo. |
| `CTRL + SHIFT + F` | Buscar en archivos | `workbench.action.findInFiles` | Predeterminado | General | Configurado; pendiente de prueba | Depende de una carpeta o espacio de trabajo. |
| ``CTRL + ` `` | Mostrar la terminal integrada | `workbench.action.terminal.toggleTerminal` | Predeterminado | General | Configurado; pendiente de prueba | La terminal recibe después las teclas que no gestione VS Code. |

## Archivos, carpetas y proyectos

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + P` | Abrir archivo, carpeta o resultado reciente | `workbench.action.quickOpen` | Predeterminado | General | Configurado; pendiente de prueba | La búsqueda rápida también permite navegar por símbolos. |
| `CTRL + SHIFT + N` | Crear una ventana nueva | `workbench.action.newWindow` | Predeterminado | General | Configurado; pendiente de prueba | El perfil predeterminado de nuevas ventanas es `Default`. |
| `CTRL + K`, `F` | Cerrar carpeta | `workbench.action.closeFolder` | Predeterminado | Carpeta abierta | Configurado; pendiente de prueba | No modifica los archivos. |
| `CTRL + SHIFT + E` | Mostrar el explorador | `workbench.view.explorer` | Predeterminado | General | Configurado; pendiente de prueba | La configuración no añade un reemplazo. |
| `CTRL + SHIFT + G` | Mostrar control de código fuente | `workbench.view.scm` | Predeterminado | General | Configurado; pendiente de prueba | El comportamiento depende del proveedor Git activo. |

## Edición, selección y navegación

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + X` / `CTRL + C` / `CTRL + V` | Cortar, copiar y pegar | `editor.action.clipboard*Action` | Predeterminado | Editor | Configurado; pendiente de prueba | En la terminal integrada prevalece el contexto de terminal. |
| `CTRL + Z` / `CTRL + Y` | Deshacer / rehacer | `undo` / `redo` | Predeterminado | Editor | Configurado; pendiente de prueba | No hay personalización de usuario. |
| `ALT + ↑` / `ALT + ↓` | Mover línea | `editor.action.moveLinesUpAction` / `editor.action.moveLinesDownAction` | Predeterminado | Editor | Configurado; pendiente de prueba | Puede depender del teclado y del gestor de ventanas. |
| `CTRL + D` | Añadir la siguiente coincidencia a la selección | `editor.action.addSelectionToNextFindMatch` | Predeterminado | Editor | Configurado; pendiente de prueba | Útil para edición múltiple. |
| `CTRL + SHIFT + K` | Eliminar línea | `editor.action.deleteLines` | Predeterminado | Editor | Configurado; pendiente de prueba | Se solapa con `r.knitRmd` en R Markdown. |
| `CTRL + ENTER` | Insertar línea debajo | `editor.action.insertLineAfter` | Predeterminado | Editor | Configurado; pendiente de prueba | R utiliza la misma tecla en archivos R/Rmd. |
| `CTRL + SHIFT + ENTER` | Insertar línea encima | `editor.action.insertLineBefore` | Predeterminado | Editor | Configurado; pendiente de prueba | R utiliza la misma tecla con condiciones de lenguaje. |
| `CTRL + G` | Ir a línea | `workbench.action.gotoLine` | Predeterminado | Editor | Configurado; pendiente de prueba | |
| `CTRL + SHIFT + O` | Ir a símbolo del archivo | `workbench.action.gotoSymbol` | Predeterminado | Editor | Configurado; pendiente de prueba | Requiere proveedor de símbolos. |
| `F8` / `SHIFT + F8` | Error o advertencia siguiente/anterior | `editor.action.marker.nextInFiles` / `editor.action.marker.prevInFiles` | Predeterminado | Editor | Configurado; pendiente de prueba | Depende de diagnósticos disponibles. |

## Búsqueda y reemplazo

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + F` | Buscar en el editor | `actions.find` | Predeterminado | Editor | Configurado; pendiente de prueba | |
| `CTRL + H` | Buscar y reemplazar | `editor.action.startFindReplaceAction` | Predeterminado | Editor | Configurado; pendiente de prueba | |
| `CTRL + SHIFT + F` | Buscar en todos los archivos | `workbench.action.findInFiles` | Predeterminado | Carpeta o espacio de trabajo | Configurado; pendiente de prueba | Respeta exclusiones del proyecto. |
| `CTRL + SHIFT + H` | Reemplazar en archivos | `workbench.action.replaceInFiles` | Predeterminado | Carpeta o espacio de trabajo | Configurado; pendiente de prueba | No se ejecutó una operación de reemplazo durante la auditoría. |

## Pestañas, grupos y paneles

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + TAB` | Cambiar al editor usado recientemente | `workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup` | Predeterminado | Editor | Configurado; pendiente de prueba | |
| `CTRL + \` | Dividir el editor | `workbench.action.splitEditor` | Predeterminado | Editor | Configurado; pendiente de prueba | La representación depende de la distribución del teclado. |
| `CTRL + 1` … `CTRL + 3` | Enfocar grupo de editor | `workbench.action.focusFirst/Second/ThirdEditorGroup` | Predeterminado | Editor | Configurado; pendiente de prueba | |
| `CTRL + B` | Mostrar u ocultar la barra lateral | `workbench.action.toggleSidebarVisibility` | Predeterminado | General | Configurado; pendiente de prueba | |
| `CTRL + J` | Mostrar u ocultar el panel | `workbench.action.togglePanel` | Predeterminado | General | Configurado; pendiente de prueba | Incluye la terminal integrada. |
| `CTRL + SHIFT + D` | Abrir ejecución y depuración | `workbench.view.debug` | Predeterminado | General | Configurado; pendiente de prueba | |
| `CTRL + SHIFT + X` | Abrir extensiones | `workbench.view.extensions` | Predeterminado | General | Configurado; pendiente de prueba | No se modificó ninguna extensión. |

## Terminal integrada

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| ``CTRL + ` `` | Alternar terminal | `workbench.action.terminal.toggleTerminal` | Predeterminado | General | Configurado; pendiente de prueba | VS Code documenta esta combinación para Linux. |
| `CTRL + SHIFT + BACKTICK` | Crear terminal | `workbench.action.terminal.createTerminal` | Predeterminado | Terminal/panel | Configurado; pendiente de prueba | `BACKTICK` representa la tecla de acento grave; depende del teclado. |
| `CTRL + C` | Copiar o enviar interrupción | `editor.action.clipboardCopyAction` o shell | Predeterminado/contextual | Editor o terminal | Pendiente | No equivale al mapa personalizado de Kitty; la terminal integrada puede entregar la tecla al proceso. |
| `CTRL + V` | Pegar | `editor.action.clipboardPasteAction` o terminal | Predeterminado/contextual | Editor o terminal | Pendiente | `terminal.integrated.ignoreBracketedPasteMode` está activado. |

La terminal integrada utiliza el shell configurado por VS Code y no hereda los
mapas de Kitty. La documentación oficial describe su apertura con
``CTRL + ` `` ([Terminal Basics](https://code.visualstudio.com/docs/terminal/getting-started)).

## Git, tareas y depuración

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + SHIFT + G` | Abrir control de código fuente | `workbench.view.scm` | Predeterminado | General | Configurado; pendiente de prueba | Git está instalado en el sistema. |
| `CTRL + SHIFT + B` | Ejecutar tarea de compilación | `workbench.action.tasks.build` | Predeterminado | Tarea disponible | Configurado; pendiente de prueba | No implica que exista una tarea en cada proyecto. |
| `F5` | Iniciar o continuar depuración | `workbench.action.debug.start` / `workbench.action.debug.continue` | Predeterminado | Depurador disponible | Configurado; pendiente de prueba | Requiere configuración y extensión compatibles. |
| `CTRL + F5` | Ejecutar sin depurar | `workbench.action.debug.run` | Predeterminado | Proyecto ejecutable | Configurado; pendiente de prueba | |
| `F6` | Pausar | `workbench.action.debug.pause` | Predeterminado | Depuración activa | Configurado; pendiente de prueba | |
| `F9` | Alternar breakpoint | `editor.debug.action.toggleBreakpoint` | Predeterminado | Editor | Configurado; pendiente de prueba | |
| `F11` | Entrar en función | `workbench.action.debug.stepInto` | Predeterminado | Depuración activa | Configurado; pendiente de prueba | |

## LaTeX Workshop

La versión instalada es LaTeX Workshop 10.20.0. Declara 44 entradas de
atajos. El mapa predeterminado activo usa `CTRL + ALT`; la variante que empieza
por `CTRL + L` solo se activa si se habilita
`latex-workshop.bind.altKeymap.enabled`, configuración que no está definida en
el archivo del usuario y cuyo valor predeterminado es `false`.

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + ALT + M` | Alternar vista matemática | `latex-workshop.toggleMathPreviewPanel` | Extensión | Lenguaje LaTeX compatible | Configurado; pendiente de prueba | |
| `CTRL + ALT + B` | Compilar | `latex-workshop.build` | Extensión | LaTeX/BibTeX y lenguajes relacionados; no `virtualWorkspace` | Configurado; pendiente de prueba | Requiere `latexmk`; está disponible. |
| `CTRL + ALT + C` | Limpiar auxiliares | `latex-workshop.clean` | Extensión | Documento LaTeX | Configurado; pendiente de prueba | Acción potencialmente destructiva sobre auxiliares. |
| `CTRL + ALT + V` | Ver PDF | `latex-workshop.view` | Extensión | Documento LaTeX | Configurado; pendiente de prueba | Usa Zathura. |
| `CTRL + ALT + J` | SyncTeX | `latex-workshop.synctex` | Extensión | Editor LaTeX con foco | Configurado; pendiente de prueba | Usa Zathura y `code -r -g`. |
| `CTRL + ALT + X` | Abrir actividad de LaTeX Workshop | `workbench.view.extension.latex-workshop-activitybar` | Extensión | General | Configurado; pendiente de prueba | |
| `CTRL + ALT + [` / `]` | Promover/degradar sección | `latex-workshop.promote-sectioning` / `demote-sectioning` | Extensión | Editor LaTeX editable | Configurado; pendiente de prueba | |
| `CTRL + L`, `CTRL + ENTER` | Insertar elemento | `latex-workshop.shortcut.item` | Extensión | LaTeX | Configurado; pendiente de prueba | Chord. |
| `CTRL + L`, `CTRL + B/I/U/E/R/T/S/C/N/6/OEM_MINUS` | Insertar estilos de texto | `latex-workshop.text*` | Extensión | LaTeX | Configurado; pendiente de prueba | Chords dependientes del lenguaje. |
| `CTRL + M`, `CTRL + B/I/R/T/S` | Insertar estilos matemáticos | `latex-workshop.math*` | Extensión | Matemática LaTeX | Configurado; pendiente de prueba | Chords. |
| `CTRL + M`, `CTRL + SHIFT + B/C` | Insertar `mathbb`/`mathcal` | `latex-workshop.mathbb` / `mathcal` | Extensión | Matemática LaTeX | Configurado; pendiente de prueba | Chords. |
| `CTRL + L`, `CTRL + L/M/W` | Expandir línea, cambiar foco de pestañas o rodear selección | Comandos integrados y `latex-workshop.surround` | Extensión | LaTeX | Configurado; pendiente de prueba | Reutiliza chords del editor. |
| `ENTER` / `ALT + ENTER` | Insertar automáticamente `\\item` | `latex-workshop.onEnterKey` / `onAltEnterKey` | Extensión | LaTeX editable; depende de `latex-workshop.bind.enter.key` | Configurado por valor predeterminado; pendiente de prueba | Puede depender de sugerencias y Vim. |

La compilación automática al guardar está configurada con
`latex-workshop.latex.autoBuild.run = "onSave"`. La extensión no se considera
probada por la mera presencia de esos ajustes.

## Python

La extensión Python 2026.10.0 declara cuatro entradas.

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `SHIFT + ENTER` | Ejecutar selección en terminal | `python.execSelectionInTerminal` | Extensión | `editorLangId == python`, foco de texto y sin campos de búsqueda | Configurado; pendiente de prueba | Es el flujo Python principal observado. |
| `SHIFT + ENTER` | Ejecutar selección en REPL nativo | `python.execInREPL` | Extensión | Igual, además `config.python.REPL.sendToNativeREPL` | Declarado; pendiente | El valor predeterminado de esa opción es `false`. |
| `ENTER` | Ejecutar en REPL | `python.execInREPLEnter` | Extensión | Editor REPL compuesto | Configurado; pendiente de prueba | Solo se activa en el contexto correspondiente. |
| `ENTER` | Ejecutar en ventana interactiva | `python.execInInteractiveWindowEnter` | Extensión | Ventana interactiva | Configurado; pendiente de prueba | No es un atajo global. |

## R y R Markdown

R 3.2.2 declara 13 entradas. R Syntax 0.1.5 no añade atajos.

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + ENTER` | Ejecutar selección | `r.runSelection` | Extensión | R o Rmd | Configurado; pendiente de prueba | Coincide con insertar línea debajo. |
| `ALT + ENTER` | Ejecutar selección conservando cursor | `r.runSelectionRetainCursor` | Extensión | R | Configurado; pendiente de prueba | |
| `CTRL + SHIFT + ENTER` | Ejecutar bloque actual | `r.runCurrentChunk` | Extensión | Rmd | Configurado; pendiente de prueba | En Rmd coincide con insertar línea encima. |
| `CTRL + ALT + P` | Ejecutar bloques anteriores | `r.runAboveChunks` | Extensión | R/Rmd | Configurado; pendiente de prueba | |
| `CTRL + SHIFT + S` | Ejecutar archivo fuente | `r.runSource` | Extensión | R | Configurado; pendiente de prueba | Coincide con Guardar como. |
| `CTRL + SHIFT + K` | Tejer R Markdown | `r.knitRmd` | Extensión | Rmd | Configurado; pendiente de prueba | Coincide con Eliminar línea. |
| `CTRL + SHIFT + ENTER` | Ejecutar fuente con eco | `r.runSourcewithEcho` | Extensión | R | Configurado; pendiente de prueba | La condición de lenguaje separa R de Rmd. |
| `CTRL + ALT + B` | Ejecutar desde el inicio hasta la línea | `r.runFromBeginningToLine` | Extensión | R | Configurado; pendiente de prueba | Coincide con compilar LaTeX en otro lenguaje. |
| `CTRL + ALT + E` | Ejecutar desde la línea hasta el final | `r.runFromLineToEnd` | Extensión | R | Configurado; pendiente de prueba | |
| `CTRL + K`, `V` | Previsualizar a un lado | `r.rmarkdown.showPreviewToSide` | Extensión | Rmd | Configurado; pendiente de prueba | Chord condicionado por lenguaje. |
| `CTRL + SHIFT + V` | Previsualizar R Markdown | `r.rmarkdown.showPreview` | Extensión | Rmd | Configurado; pendiente de prueba | Puede competir con pegar como texto. |
| `CTRL + ALT + H` | Abrir historial interactivo | `r.interactive.history` | Extensión | Sesión R interactiva | Configurado; pendiente de prueba | |

## ChatGPT/Codex

| Atajo | Función | Comando | Origen | Contexto | Estado | Observaciones |
|---|---|---|---|---|---|---|
| `CTRL + N` | Nueva conversación | `chatgpt.newChat` | Extensión | `chatgpt.supportsNewChatKeyShortcut` | Configurado; pendiente de prueba | Posible solapamiento con nueva ventana/archivo o el chat integrado de VS Code. |

## Atajos personalizados

No existe `~/.config/Code/User/keybindings.json`, por lo que no hay atajos
personales activos, reglas de eliminación ni comandos sobrescritos por el
usuario documentados en esta instalación.

Los atajos aportados por LaTeX Workshop, Python, R y ChatGPT/Codex son
personalizaciones de extensiones, no configuraciones escritas en el perfil del
usuario.

## Solapamientos y condiciones `when`

### Coincidencias declaradas

- `CTRL + SHIFT + S`: Guardar como frente a `r.runSource` en R.
- `CTRL + SHIFT + K`: Eliminar línea frente a `r.knitRmd` en Rmd.
- `CTRL + ENTER`: Insertar línea debajo frente a `r.runSelection` en R/Rmd.
- `CTRL + SHIFT + ENTER`: Insertar línea encima frente a ejecución de bloques o
  fuente en R/Rmd.
- `CTRL + ALT + B`: Compilar LaTeX frente a ejecutar desde el inicio en R.
- `CTRL + SHIFT + V`: Pegado como texto frente a previsualización R Markdown.
- `CTRL + N`: nueva conversación de ChatGPT/Codex frente a acciones de nueva
  ventana, archivo o chat.

### Estado funcional

Estas coincidencias se deducen de los manifiestos y de las condiciones `when`.
No se comprobó cuál comando gana cuando varias reglas son elegibles. Las
condiciones de lenguaje suelen separar R, Rmd y LaTeX, pero la prioridad real
de VS Code requiere inspección interactiva o la vista efectiva de atajos.

No se encontraron colisiones exactas con los atajos globales de Hyprland
revisados: Hyprland utiliza principalmente `SUPER`, mientras que estas reglas
usan `CTRL`, `ALT`, `SHIFT` y chords. `SUPER + E` continúa abriendo Yazi, no VS
Code.

## Funciones útiles sin atajo directo

Las siguientes capacidades están disponibles mediante la paleta de comandos o
menús, pero no tienen un atajo de usuario identificado en la auditoría:

- comandos adicionales de LaTeX Workshop, como acciones específicas de recetas,
  limpieza ampliada y operaciones de proyectos;
- comandos de R para paquetes, instalación, pruebas y ejecución de chunks no
  cubiertos por las 13 entradas declaradas;
- comandos de Rainbow CSV para lint, RBQL y operaciones de CSV;
- comandos específicos de Python, Pylance y depuradores que dependen del
  contexto del proyecto;
- tareas definidas por cada proyecto y comandos de extensiones instaladas.

La ausencia de un atajo no implica que la función no exista.

## Limitaciones de verificación

- No se inició VS Code ni se ejecutaron comandos que pudieran modificar
  proyectos.
- No hubo pruebas interactivas con documentos LaTeX, Python, R o R Markdown.
- No se verificó la prioridad efectiva entre reglas coincidentes.
- Los estados `Configurado` significan que la entrada está declarada por VS
  Code o una extensión instalada; `pendiente de prueba` significa que no se
  confirmó su ejecución individual.
- La enumeración de atajos predeterminados se limita a los comandos esenciales;
  la lista completa se consulta desde `Preferences: Open Default Keyboard
  Shortcuts (JSON)` o la [referencia oficial de VS Code](https://code.visualstudio.com/docs/reference/default-keybindings).

## Referencias locales

- [Índice de atajos](README.md)
- [Arch Linux](../05-arch-linux.md)
- [Documentación de LaTeX](../comandos/desarrollo/latex.md)
- Configuración activa no versionada: `~/.config/Code/User/settings.json`
