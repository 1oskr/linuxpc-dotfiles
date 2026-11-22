# Atajos de Kitty

Kitty está instalado en la versión `0.49.2`. Su modificador principal
predeterminado es `CTRL + SHIFT` (`kitty_mod`). La configuración activa
`~/.config/kitty/kitty.conf` está enlazada a
[`kitty.conf`](../../.config/kitty/kitty.conf) e incluye el tema activo, que no
define atajos.

La configuración no usa `clear_all_shortcuts`, no desmapea combinaciones y no
cambia `kitty_mod`; los atajos predeterminados de Kitty permanecen
configurados. Ningún atajo de esta página se marca como probado de forma
individual: la auditoría verificó la configuración, no su ejecución interactiva.

## Leyenda

| Tecla | Significado |
|---|---|
| `CTRL` | Tecla Control. |
| `SHIFT` | Tecla Mayús. |
| `ALT` | Tecla Alt. |
| `SUPER` | Tecla Super o Meta. |
| `KP_ADD` / `KP_SUBTRACT` | Teclas de suma y resta del teclado numérico. |

## Atajos personalizados

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + C` | Copiar la selección o interrumpir el programa activo | Personalizado | Configurado; pendiente de prueba | Ejecuta `copy_or_interrupt`: si hay selección copia; si no, envía la interrupción al programa. |
| `CTRL + V` | Pegar desde el portapapeles | Personalizado | Configurado; pendiente de prueba | Ejecuta `paste_from_clipboard` antes de que la combinación llegue a una TUI. |

`CTRL + C` y `CTRL + V` no sustituyen los mapas predeterminados
`CTRL + SHIFT + C` y `CTRL + SHIFT + V`; los complementan. La primera
combinación cambia de función cuando hay una selección activa, por lo que puede
ser relevante al trabajar con programas interactivos.

## Ventanas y pestañas

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + ENTER` | Crear una terminal en la pestaña actual | Predeterminado | Configurado; pendiente de prueba | Ejecuta `new_window`. |
| `CTRL + SHIFT + N` | Crear una ventana de Kitty | Predeterminado | Configurado; pendiente de prueba | Ejecuta `new_os_window`. |
| `CTRL + SHIFT + W` | Cerrar terminal activa | Predeterminado | Configurado; pendiente de prueba | Ejecuta `close_window`. |
| `CTRL + SHIFT + ] / [` | Enfocar la terminal siguiente/anterior | Predeterminado | Configurado; pendiente de prueba | Ejecuta `next_window` / `previous_window`. |
| `CTRL + SHIFT + 1` … `CTRL + SHIFT + 0` | Enfocar terminal 1…10 | Predeterminado | Configurado; pendiente de prueba | Ejecuta `first_window` … `tenth_window`. |
| `CTRL + SHIFT + F / B` | Reordenar la terminal activa | Predeterminado | Configurado; pendiente de prueba | Ejecuta `move_window_forward` / `move_window_backward`. |
| `CTRL + SHIFT + F7 / F8` | Elegir o intercambiar una terminal visible | Predeterminado | Configurado; pendiente de prueba | Ejecuta `focus_visible_window` / `swap_with_window`. |
| `CTRL + SHIFT + T` | Crear pestaña | Predeterminado | Configurado; pendiente de prueba | Ejecuta `new_tab`. |
| `CTRL + SHIFT + Q` | Cerrar pestaña | Predeterminado | Configurado; pendiente de prueba | Ejecuta `close_tab`. |
| `CTRL + SHIFT + RIGHT / LEFT` | Ir a la pestaña siguiente/anterior | Predeterminado | Configurado; pendiente de prueba | `CTRL + TAB` y `CTRL + SHIFT + TAB` son alternativas. |
| `CTRL + SHIFT + . / ,` | Mover pestaña adelante/atrás | Predeterminado | Configurado; pendiente de prueba | Ejecuta `move_tab_forward` / `move_tab_backward`. |
| `CTRL + SHIFT + ALT + T` | Asignar título a la pestaña | Predeterminado | Configurado; pendiente de prueba | Ejecuta `set_tab_title`. |
| `CTRL + SHIFT + L` | Cambiar disposición de terminales | Predeterminado | Configurado; pendiente de prueba | Ejecuta `next_layout`. |

La barra de pestañas está configurada como oculta en
[`kitty.conf`](../../.config/kitty/kitty.conf), pero las pestañas y sus atajos
continúan disponibles.

## Divisiones y navegación entre terminales

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + R` | Iniciar redimensionamiento de terminal | Predeterminado | Configurado; pendiente de prueba | Ejecuta `start_resizing_window`; es útil con más de una terminal visible. |
| `CTRL + SHIFT + ] / [` | Cambiar entre terminales de la pestaña | Predeterminado | Configurado; pendiente de prueba | Navegación secuencial, no direccional. |
| `CTRL + SHIFT + 1` … `CTRL + SHIFT + 0` | Enfocar terminal por posición | Predeterminado | Configurado; pendiente de prueba | Navegación directa entre hasta diez terminales. |

Kitty ofrece divisiones mediante `launch --location=hsplit` y
`launch --location=vsplit`, pero la configuración actual no asigna atajos
directos para crearlas. Tampoco hay un atajo directo configurado para
`neighboring_window` o `move_window` direccional.

## Portapapeles y selección

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + C` | Copiar selección | Predeterminado | Configurado; pendiente de prueba | Ejecuta `copy_to_clipboard`. |
| `CTRL + SHIFT + V` | Pegar portapapeles | Predeterminado | Configurado; pendiente de prueba | Ejecuta `paste_from_clipboard`. |
| `CTRL + SHIFT + S` / `SHIFT + INSERT` | Pegar selección primaria | Predeterminado | Configurado; pendiente de prueba | Ejecuta `paste_from_selection`. |
| `CTRL + SHIFT + O` | Enviar selección al programa configurado | Predeterminado | Configurado; pendiente de prueba | Ejecuta `pass_selection_to_program`. |

No existen mapas de mouse personalizados. Se mantienen las selecciones
predeterminadas de Kitty: clic izquierdo para comenzar selección, doble clic
para palabra, triple clic para línea y clic central para pegar la selección
primaria.

## Búsqueda e historial

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + UP/DOWN` | Desplazarse una línea | Predeterminado | Configurado; pendiente de prueba | Ejecuta `scroll_line_up/down smooth`. |
| `CTRL + SHIFT + K/J` | Desplazarse una línea | Predeterminado | Configurado; pendiente de prueba | Alternativas basadas en letras. |
| `CTRL + SHIFT + PAGE UP/DOWN` | Desplazarse una página | Predeterminado | Configurado; pendiente de prueba | Ejecuta `scroll_page_up/down`. |
| `CTRL + SHIFT + HOME/END` | Ir al inicio/final del historial | Predeterminado | Configurado; pendiente de prueba | Ejecuta `scroll_home/end`. |
| `CTRL + SHIFT + Z/X` | Ir al prompt anterior/siguiente | Predeterminado | Configurado; pendiente de prueba | Ejecuta `scroll_to_prompt`; requiere shell integration. |
| `CTRL + SHIFT + H` | Abrir historial en un pager | Predeterminado | Configurado; pendiente de prueba | Ejecuta `show_scrollback`; requiere shell integration. |
| `CTRL + SHIFT + G` | Mostrar la última salida visitada | Predeterminado | Configurado; pendiente de prueba | Ejecuta `show_last_command_output`; requiere shell integration. |
| `CTRL + SHIFT + /` | Buscar en el historial | Predeterminado | Configurado; pendiente de prueba | Ejecuta `search_scrollback`. |

La integración de shell y `copysalida` están descritas en
[Arch Linux](../05-arch-linux.md#copysalida); esta página no sustituye esa
documentación.

## Tamaño de fuente y apariencia

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + = / + / KP_ADD` | Aumentar tamaño de fuente | Predeterminado | Configurado; pendiente de prueba | Ejecuta `change_font_size all +2.0`. |
| `CTRL + SHIFT + - / KP_SUBTRACT` | Reducir tamaño de fuente | Predeterminado | Configurado; pendiente de prueba | Ejecuta `change_font_size all -2.0`. |
| `CTRL + SHIFT + BACKSPACE` | Restablecer tamaño de fuente | Predeterminado | Configurado; pendiente de prueba | Ejecuta `change_font_size all 0`. |
| `CTRL + SHIFT + A`, luego `M/L/1/D` | Ajustar opacidad | Predeterminado | Configurado; pendiente de prueba | Secuencia: aumentar, reducir, fijar a 1 o restablecer la opacidad. |

Los temas versionados y el archivo activo derivado se documentan en
[Dotfiles y Git](../07-dotfiles-git.md#kitty).

## Configuración y herramientas

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + F1` | Abrir documentación de Kitty | Predeterminado | Configurado; pendiente de prueba | Ejecuta `show_kitty_doc overview`. |
| `CTRL + SHIFT + F2` | Editar configuración | Predeterminado | Configurado; pendiente de prueba | Ejecuta `edit_config_file`. |
| `CTRL + SHIFT + F3` | Abrir paleta de comandos | Predeterminado | Configurado; pendiente de prueba | Ejecuta `command_palette`. |
| `CTRL + SHIFT + F5` | Recargar configuración | Predeterminado | Configurado; pendiente de prueba | Ejecuta `load_config_file`. |
| `CTRL + SHIFT + F6` | Mostrar diagnóstico de configuración | Predeterminado | Configurado; pendiente de prueba | Ejecuta la acción interna `debug_config`. |
| `CTRL + SHIFT + ESCAPE` | Abrir shell de Kitty | Predeterminado | Configurado; pendiente de prueba | Ejecuta `kitty_shell window`. |
| `CTRL + SHIFT + F10 / F11` | Alternar maximizado/pantalla completa | Predeterminado | Configurado; pendiente de prueba | Ejecuta `toggle_maximized` / `toggle_fullscreen`. |
| `CTRL + SHIFT + DELETE` | Reiniciar la terminal activa | Predeterminado | Configurado; pendiente de prueba | Ejecuta `clear_terminal reset active`; puede interrumpir programas. |

## Otras funciones útiles

| Atajo | Función | Origen | Estado | Observaciones |
|---|---|---|---|---|
| `CTRL + SHIFT + E` | Detectar y abrir URL | Predeterminado | Configurado; pendiente de prueba | Ejecuta `open_url_with_hints`. |
| `CTRL + SHIFT + P`, luego `F` | Elegir ruta y pasarla a la terminal | Predeterminado | Configurado; pendiente de prueba | Ejecuta `kitten hints --type path --program -`. |
| `CTRL + SHIFT + P`, luego `SHIFT + F` | Abrir una ruta elegida | Predeterminado | Configurado; pendiente de prueba | Ejecuta `kitten hints --type path`. |
| `CTRL + SHIFT + P`, luego `C/D` | Elegir archivo/directorio | Predeterminado | Configurado; pendiente de prueba | Ejecuta `kitten choose-files`. |
| `CTRL + SHIFT + P`, luego `L/W/H/N/Y` | Elegir línea, palabra, hash, número de línea o enlace | Predeterminado | Configurado; pendiente de prueba | Secuencias de `kitten hints`. |
| `CTRL + SHIFT + U` | Introducir carácter Unicode | Predeterminado | Configurado; pendiente de prueba | Ejecuta `kitten unicode_input`. |

## Conflictos y alcance

No se detectaron combinaciones exactas compartidas con los atajos globales de
[Hyprland](hyprland.md): Kitty usa principalmente `CTRL + SHIFT` y Hyprland
usa `SUPER`, `ALT` y teclas multimedia. Los únicos conflictos comprobados son
semánticos: `CTRL + C` copia una selección existente en vez de interrumpir, y
`CTRL + V` es capturado por Kitty antes de llegar a la aplicación de terminal.

Los mapas predeterminados incluyen fallback para teclados no latinos. Los dos
mapas personalizados no declaran ese fallback; no hay un remapeo de teclado
propio de Kitty en la configuración actual.

## Fuentes

- [`kitty.conf`](../../.config/kitty/kitty.conf) define los dos mapas
  personalizados y conserva los predeterminados.
- La documentación oficial instalada con Kitty 0.49.2 describe los mapas
  incorporados en `/usr/share/doc/kitty/kitty.conf` y las acciones asociadas.
- [Arch Linux](../05-arch-linux.md#kitty) conserva la integración de shell,
  títulos y temas.
