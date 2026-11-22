# Atajos de LinuxPC

Índice de atajos configurados para el entorno Arch Linux. Este directorio
describe combinaciones registradas y sus acciones declaradas; no sustituye la
configuración activa ni confirma por sí solo el funcionamiento de cada acción.

## Leyenda

| Tecla | Significado |
|---|---|
| `SUPER` | Tecla Super o Meta. |
| `ALT` | Tecla Alt. |
| `CTRL` | Tecla Control. |
| `SHIFT` | Tecla Mayús. |
| `XF86Audio…` | Tecla multimedia expuesta por el teclado. |

## Convenciones globales

### Notación

- `CTRL`, `ALT`, `SHIFT` y `SUPER` representan modificadores.
- `ENTER`, `ESC` y `SPACE` representan las teclas de entrada, escape y espacio.
- `LEFT`, `RIGHT`, `UP` y `DOWN` representan las teclas de dirección.

### Estados

- **Declarado**: identificado en documentación o código.
- **Configurado**: presente en una configuración inspeccionada.
- **Registrado**: confirmado en el registro de una aplicación o compositor.
- **Probado**: verificado funcionalmente.
- **Pendiente**: requiere comprobación adicional.

Un estado `Configurado` o `Registrado` no implica necesariamente que el
atajo haya sido probado funcionalmente.

## Índice

| Área | Documento | Estado |
|---|---|---|
| Hyprland | [Atajos de Hyprland](hyprland.md) | Inventario de 67 atajos activos de Hyprland. |
| Kitty | [Atajos de Kitty](kitty.md) | Configuración y atajos predeterminados de Kitty 0.49.2. |
| Yazi | [Atajos de Yazi](yazi.md) | Configuración local y atajos predeterminados de Yazi 26.9.1. |
| Thunar | [Atajos de Thunar](thunar.md) | Aceleradores GTK y configuración persistida de Thunar 4.20.10. |
| Firefox | [Atajos de Firefox](firefox.md) | Atajos de Firefox 157.0.1 y comandos declarados por sus extensiones. |
| VS Code | [Atajos de VS Code](vscode.md) | Atajos predeterminados y de las extensiones instaladas en VS Code 1.140.0. |
| Rofi | [Atajos de Rofi](rofi.md) | Atajos internos de Rofi 2.0.0 e integración con los menús de LinuxPC. |
| Satty | [Atajos de Satty](satty.md) | Atajos de Satty 0.22.0 e integración de anotaciones con Hyprland. |

## Atajos esenciales

| Atajo | Función | Detalle |
|---|---|---|
| `SUPER + RETURN` | Abrir terminal | Inicia Kitty. |
| `SUPER + SPACE` | Abrir aplicaciones | Muestra el lanzador Rofi. |
| `SUPER + TAB` | Seleccionar ventana | Abre el modo `window` de Rofi. |
| `ALT + TAB` | Ventana siguiente | Avanza con Hyprland. |
| `ALT + SHIFT + TAB` | Ventana anterior | Retrocede con Hyprland. |
| `SUPER + A` | Workspace anterior | Navega en el monitor actual con `r-1`. |
| `SUPER + D` | Workspace siguiente | Navega en el monitor actual con `r+1`. |
| `SUPER + 1` … `SUPER + 9` | Ir a un workspace | Enfoca el workspace elegido. |
| `SUPER + SHIFT + 1` … `SUPER + SHIFT + 9` | Mover una ventana | Mueve la ventana activa y sigue el workspace. |
| `SUPER + L` | Bloquear sesión | Solicita el bloqueo de la sesión actual. |
| `SUPER + SHIFT + S` | Copiar una región | Captura una región al portapapeles. |
| `SUPER + ALT + S` | Copiar texto de una región | Reconoce texto en español e inglés y lo copia al portapapeles. |

## Referencias técnicas

- [Atajos de Hyprland](hyprland.md) mantiene el inventario de combinaciones.
- [Arch Linux](../05-arch-linux.md) conserva el comportamiento verificado de
  workspaces, grupos, grabación de pantalla y Hyprsunset, además del registro
  histórico de la integración anterior de WordReference.
- [Inventario declarativo de Arch](../17-inventario-arch.md) conserva las
  dependencias declaradas del entorno.
- La fuente de configuración es
  [`binds.lua`](../../.config/hypr/modules/binds.lua); la carga del módulo está
  definida en [`hyprland.lua`](../../.config/hypr/hyprland.lua).

## Estados usados

Cada fila del inventario combina tres evidencias independientes:

- **Registrado**: `hyprctl -j binds` registró la combinación mediante
  `__lua`.
- **Acción identificada**: la acción se determinó desde la declaración Lua y,
  cuando corresponde, desde el script invocado.
- **Probado** o **pendiente**: expresa si la documentación técnica vigente
  acredita una prueba funcional individual. Un atajo registrado no se
  considera probado solo por estar cargado.
