# Politica de seguridad

Este repositorio es un sitio estatico (HTML, CSS y JavaScript sin dependencias ni servidor).

## Reportar un problema

Si encuentras un enlace roto, un dato personal expuesto por error o una vulnerabilidad en el sitio, escribe a kikeramirez160418@gmail.com o abre un aviso privado en la pestana Security del repositorio. No publiques los detalles en un issue abierto.

## Que se revisa

- No hay formularios que envien datos a un servidor: el formulario de contacto abre el cliente de correo con `mailto:`.
- Las unicas llamadas externas son la fuente tipografica de Google Fonts, los iconos de skillicons.dev y la API publica de GitHub.
- No se versionan secretos ni archivos `.env`.
