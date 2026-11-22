# Atajos de Yazi

Yazi está instalado en la versión `26.9.1` (Arch Linux, 2026-09-04). Este
inventario cubre el mapa predeterminado de esa versión y las personalizaciones
de `~/.config/yazi/keymap.toml`.

Los atajos están **configurados** cuando proceden del mapa predeterminado o de
la configuración local inspeccionada. Todos quedan **pendientes de prueba**:
esta documentación no acredita una ejecución interactiva individual.

Yazi se abre con `SUPER + E` mediante `kitty -e yazi`; esa combinación se
documenta en [Hyprland](hyprland.md). Los cinco archivos declarativos están
incorporados en [`.config/yazi/`](../../.config/yazi/) y forman parte del
historial Git. La copia activa enlaza individualmente `init.lua`,
`keymap.toml`, `package.toml`, `theme.toml` y `yazi.toml` hacia el repositorio;
`~/.config/yazi/plugins/` permanece como directorio físico local.

La migración se realizó después de crear el respaldo local
`/home/oscar/.config/yazi-backup-20261030-153034`. Ese respaldo pertenece a
esta máquina y no se presupone disponible durante una instalación nueva.

## Leyenda y secuencias

| Notación | Significado |
|---|---|
| `CTRL`, `ALT`, `SHIFT` | Teclas modificadoras. |
| `↑`, `↓`, `←`, `→` | Flechas de dirección. |
| `g → d` | Secuencia: pulsar `g` y luego `d`; no se pulsan a la vez. |
| `A / B` | Alternativas para la misma acción. |

## Atajos esenciales

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `j` / `k` | Bajar / subir en la lista | Predeterminado | Gestor | Configurado; pendiente | Las flechas son alternativas. |
| `h` / `l` | Directorio padre / entrar | Predeterminado | Gestor | Configurado; pendiente | |
| `g → d` | Abrir el repositorio de dotfiles | Personalizado | Gestor | Configurado; pendiente | Ruta existente. |
| `Space` | Seleccionar y avanzar | Predeterminado | Gestor | Configurado; pendiente | |
| `y` / `x` / `p` | Copiar / cortar / pegar | Predeterminado | Gestor | Configurado; pendiente | Usa el búfer de Yazi. |
| `r` | Renombrar | Predeterminado | Gestor | Configurado; pendiente | |
| `/` / `f` | Buscar coincidencia / filtrar lista | Predeterminado | Gestor | Configurado; pendiente | |
| `Tab` | Abrir vista previa puntual | Predeterminado | Gestor | Configurado; pendiente | |
| `~` / `F1` | Abrir ayuda | Predeterminado | Gestor | Configurado; pendiente | |

## Atajos personalizados

Estas entradas usan `mgr.prepend_keymap`; tienen prioridad sobre los valores
predeterminados que coinciden.

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `g → h` | Ir a Home | Personalizado | Gestor | Configurado; pendiente | Conserva la acción predeterminada. |
| `g → d` | Ir a `~/linuxpc-dotfiles` | Personalizado | Gestor | Configurado; pendiente | Sustituye el destino predeterminado `~/Downloads`. |
| `g → w` | Ir a `~/Imágenes/Wallpapers` | Personalizado | Gestor | Configurado; pendiente | Directorio local verificado. |
| `g → m` | Ir a `/mnt/hdd` | Personalizado | Gestor | Configurado; pendiente | El punto de montaje existe. |
| `g → c` | Ir a `~/linuxpc-dotfiles/docs/comandos` | Personalizado | Gestor | Configurado; pendiente | Sustituye el destino predeterminado `~/.config`. |
| `g → t` | Ir a la papelera | Personalizado | Gestor | Configurado; pendiente | Abre `~/.local/share/Trash/files`, en lugar de `plugin trash`. |
| `c → m` | Cambiar permisos | Personalizado | Gestor | Configurado; pendiente | Ejecuta `plugin chmod`; puede alterar permisos. |

## Navegación entre directorios

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `j` / `↓`, `k` / `↑` | Mover cursor | Predeterminado | Gestor | Configurado; pendiente | |
| `g → g`, `G`, `Home`, `End` | Ir al inicio o final | Predeterminado | Gestor | Configurado; pendiente | |
| `CTRL + U/D`, `CTRL + B/F` | Media página / página arriba o abajo | Predeterminado | Gestor | Configurado; pendiente | `Page Up/Down` y sus variantes con `SHIFT` son alternativas. |
| `h` / `←`, `l` / `→` | Directorio padre / entrar | Predeterminado | Gestor | Configurado; pendiente | |
| `H` / `L` | Historial atrás / adelante | Predeterminado | Gestor | Configurado; pendiente | |
| `z` / `Z` | Saltar con fzf / zoxide | Predeterminado | Gestor | Configurado; pendiente | Ambas dependencias están instaladas. |
| `g → Space` | Cambiar directorio interactivamente | Predeterminado | Gestor | Configurado; pendiente | |
| `g → f` | Seguir enlace simbólico | Predeterminado | Gestor | Configurado; pendiente | |

## Selección y operaciones de archivos

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `Space` | Alternar selección y avanzar | Predeterminado | Gestor | Configurado; pendiente | |
| `CTRL + A` / `CTRL + R` | Seleccionar todo / invertir selección | Predeterminado | Gestor | Configurado; pendiente | |
| `v` / `V` | Modo visual de selección / deselección | Predeterminado | Gestor | Configurado; pendiente | |
| `y` / `x` | Copiar / cortar selección | Predeterminado | Gestor | Configurado; pendiente | |
| `p` / `P` | Pegar / pegar sobrescribiendo | Predeterminado | Gestor | Configurado; pendiente | `P` puede sobrescribir archivos. |
| `Y` / `X` | Cancelar estado de copia o corte | Predeterminado | Gestor | Configurado; pendiente | |
| `-` / `_` / `CTRL + -` | Enlace simbólico absoluto / relativo / enlace duro | Predeterminado | Gestor | Configurado; pendiente | |
| `d` / `D` | Enviar a papelera / eliminar permanentemente | Predeterminado | Gestor | Configurado; pendiente | `D` elimina sin recuperación. |
| `c → c/C/d/D/f/n` | Copiar ruta, URL, directorio, nombre o nombre sin extensión | Predeterminado | Gestor | Configurado; pendiente | Secuencias de copia al portapapeles. |

## Creación y renombrado

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `a` | Crear archivo o directorio | Predeterminado | Gestor | Configurado; pendiente | Un nombre terminado en `/` crea directorio. |
| `A` | Crear varios archivos | Predeterminado | Gestor | Configurado; pendiente | |
| `r` | Renombrar selección | Predeterminado | Gestor | Configurado; pendiente | El cursor comienza antes de la extensión. |

## Búsqueda y filtros

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `s` / `S` | Buscar por nombre con `fd` / contenido con `rg` | Predeterminado | Gestor | Configurado; pendiente | `fd` y `ripgrep` están instalados. |
| `CTRL + S` | Cancelar búsqueda en curso | Predeterminado | Gestor | Configurado; pendiente | |
| `f` | Filtrar archivos | Predeterminado | Gestor | Configurado; pendiente | Usa coincidencia inteligente. |
| `/` / `?` | Buscar siguiente / anterior | Predeterminado | Gestor | Configurado; pendiente | |
| `n` / `N` | Ir a coincidencia siguiente / anterior | Predeterminado | Gestor | Configurado; pendiente | |

## Pestañas y previsualización

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `t → t` / `t → r` | Crear pestaña / renombrarla | Predeterminado | Gestor | Configurado; pendiente | |
| `1` … `9` | Cambiar a pestaña 1…9 | Predeterminado | Gestor | Configurado; pendiente | |
| `[` / `]` | Pestaña anterior / siguiente | Predeterminado | Gestor | Configurado; pendiente | |
| `{` / `}` | Reordenar pestaña | Predeterminado | Gestor | Configurado; pendiente | |
| `Tab` | Abrir o cerrar vista previa puntual | Predeterminado | Gestor / vista previa | Configurado; pendiente | |
| `J` / `K` | Desplazar vista previa cinco unidades | Predeterminado | Gestor | Configurado; pendiente | |
| `w` | Abrir tareas | Predeterminado | Gestor | Configurado; pendiente | |
| `j/k`, `Enter`, `x` | Navegar, inspeccionar o cancelar tarea | Predeterminado | Tareas | Configurado; pendiente | `Esc`, `CTRL + C` o `w` cierran el panel. |

## Ordenamiento y visualización

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `.` | Mostrar u ocultar archivos ocultos | Predeterminado | Gestor | Configurado; pendiente | |
| `m → s/p/b/m/o/n` | Mostrar tamaño, permisos, fecha de creación o modificación, propietario o nada | Predeterminado | Gestor | Configurado; pendiente | Cambia el modo de línea. |
| `, → m/M` | Ordenar por modificación ascendente / descendente | Predeterminado | Gestor | Configurado; pendiente | También muestra fecha de modificación. |
| `, → b/B` | Ordenar por creación ascendente / descendente | Predeterminado | Gestor | Configurado; pendiente | |
| `, → e/E`, `a/A`, `n/N` | Ordenar por extensión, alfabeto o orden natural | Predeterminado | Gestor | Configurado; pendiente | Mayúscula invierte el orden. |
| `, → s/S` / `r` | Ordenar por tamaño / orden aleatorio | Predeterminado | Gestor | Configurado; pendiente | Tamaño también muestra tamaño. |

## Comandos y plugins

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `Enter` / `o` | Abrir selección | Predeterminado | Gestor | Configurado; pendiente | Las reglas locales eligen abridor según tipo. |
| `SHIFT + Enter` / `O` | Elegir abridor interactivamente | Predeterminado | Gestor | Configurado; pendiente | |
| `;` / `:` | Ejecutar shell no bloqueante / bloqueante | Predeterminado | Gestor | Configurado; pendiente | Solicita un comando interactivo. |
| `c → m` | Abrir plugin chmod | Personalizado | Gestor | Configurado; pendiente | Acción potencialmente destructiva. |

Los abridores locales son `imv` para imágenes, `vlc` para vídeo, `zathura`
para PDF y `code --reuse-window` para texto y código. Están declarados en
`~/.config/yazi/yazi.toml`.

`chmod.yazi`, `git.yazi` y `full-border.yazi` están instalados. `full-border`
solo modifica la presentación. `git.yazi` se inicializa, pero falta
`plugin.prepend_fetchers` en `yazi.toml`; sus indicadores Git no quedan
activados por esa inicialización.

## Ayuda y modos de entrada

| Atajo | Función | Origen | Modo | Estado | Observaciones |
|---|---|---|---|---|---|
| `~` / `F1` | Abrir ayuda | Predeterminado | Gestor y diálogos | Configurado; pendiente | |
| `Esc` / `CTRL + [` | Cancelar o volver | Predeterminado | Gestor y diálogos | Configurado; pendiente | |
| `q` / `Q` | Salir / salir sin escribir directorio | Predeterminado | Gestor | Configurado; pendiente | |
| `CTRL + C` | Cerrar pestaña o salir si es la última | Predeterminado | Gestor | Configurado; pendiente | Véase la interacción con Kitty. |
| `CTRL + Z` | Suspender Yazi | Predeterminado | Gestor | Configurado; pendiente | |
| `y` / `n`, `Enter` | Confirmar / cancelar | Predeterminado | Confirmación | Configurado; pendiente | Incluye eliminación y sobrescritura. |
| `i/a/v/r`, `h/j/k/l`, `b/w/e`, `0/$` | Edición y movimiento estilo Vim | Predeterminado | Entrada de texto | Configurado; pendiente | Para crear, renombrar, filtrar y buscar. |
| `CTRL + P/N`, flechas, `ALT + J/K` | Historial o navegación de completado | Predeterminado | Entrada y completado | Configurado; pendiente | |

## Límites y dependencias

- Los cinco archivos declarativos están versionados en `.config/yazi/` y la
  configuración activa los enlaza individualmente. Los plugins gestionados por
  `ya pkg`, la caché y el estado local permanecen fuera del repositorio.
- Una operación de `ya pkg` que modifique `package.toml` podría escribir en el
  repositorio mediante el enlace simbólico. Las operaciones que cambien el
  manifiesto deben revisarse como cambios de configuración.
- Kitty configura `CTRL + C` como `copy_or_interrupt`. Si hay una selección de
  terminal activa, puede copiarla antes de que Yazi reciba el atajo para cerrar
  pestaña. La interacción se identificó por configuración y queda pendiente de
  prueba interactiva. Véase [Kitty](kitty.md#atajos-personalizados).
- No hay una combinación de Yazi que coincida exactamente con los atajos
  globales de Hyprland: estos usan `SUPER`, mientras Yazi usa teclas sin ese
  modificador. `SUPER + E` lanza Yazi desde Hyprland.
- Las acciones `D`, `P` y `c → m` pueden eliminar permanentemente,
  sobrescribir o cambiar permisos, respectivamente.

## Fuentes

- [`init.lua`](../../.config/yazi/init.lua) inicializa los plugins declarados.
- [`keymap.toml`](../../.config/yazi/keymap.toml) define los siete atajos
  personalizados.
- [`package.toml`](../../.config/yazi/package.toml) fija los plugins y sus
  revisiones.
- [`theme.toml`](../../.config/yazi/theme.toml) define la presentación.
- [`yazi.toml`](../../.config/yazi/yazi.toml) define abridores y reglas locales.
- [Mapa predeterminado de Yazi](https://github.com/sxyazi/yazi/blob/shipped/yazi-config/preset/keymap-default.toml)
  corresponde a la configuración distribuida por Yazi.
- [Guía de comandos de Yazi](../comandos/terminal/yazi.md) contiene material
  ampliado sobre permisos; su versión y el estado de algunos atajos difieren
  de la configuración auditada aquí.
