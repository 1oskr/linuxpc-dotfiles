# Documentación LinuxPC

Registro técnico del diseño, instalación, configuración, mantenimiento y recuperación del equipo.

## Estado actual

- Arch Linux como sistema principal.
- Bazzite como sistema dedicado a videojuegos.
- Windows 11 para compatibilidad.
- GRUB como gestor de arranque principal.
- Arch y Bazzite usan Btrfs.
- HDD NTFS compartido entre los tres sistemas.
- Dotfiles respaldados mediante Git y GitHub.

## Documentos

[Contexto general del proyecto](PROJECT_CONTEXT.md)

1. [Arquitectura del equipo](01-arquitectura.md)
2. [Particiones y sistemas de archivos](02-particiones.md)
3. [Arranque y GRUB](03-grub.md)
4. [HDD compartido](04-hdd-compartido.md)
5. [Arch Linux](05-arch-linux.md)
6. [Bazzite](06-bazzite.md)
7. [Dotfiles y Git](07-dotfiles-git.md)
8. [Recuperación del sistema](08-recuperacion.md)
9. [Roadmap maestro ejecutable](09-roadmap.md)
10. [Snapshots con Snapper](10-snapshots-snapper.md)
11. [Mapa de datos y objetivos de recuperación](11-mapa-datos-recuperacion.md)
12. [Copia independiente de datos críticos](12-copia-independiente.md)
13. [Prueba integral de restauración](13-prueba-restauracion.md)
14. [Rollback permanente de Arch Linux](14-rollback-permanente.md)
15. [Matriz de fuente de verdad](15-matriz-fuente-de-verdad.md)
16. [Límites de configuración](16-limites-configuracion.md)
17. [Inventario declarativo de Arch Linux](17-inventario-arch.md)
18. [Inventario de configuración del sistema](18-inventario-configuracion-sistema.md)
19. [Contrato de reconstrucción de Arch Linux](19-contrato-reconstruccion-arch.md)
20. [Atajos de LinuxPC](atajos/README.md)

## Principios

- Cada modificación importante debe quedar documentada.
- Toda configuración importante debe mantenerse en Git.
- Los cambios deben ser reversibles.
- La estabilidad tiene prioridad sobre la estética.
- No deben almacenarse contraseñas, claves privadas ni información sensible.
