# Portafolio de Luis Enrique González Ramírez

[![CI](https://github.com/KikeGonRam/KikeGonRam.github.io/actions/workflows/ci.yml/badge.svg)](https://github.com/KikeGonRam/KikeGonRam.github.io/actions/workflows/ci.yml)
[![Deploy](https://github.com/KikeGonRam/KikeGonRam.github.io/actions/workflows/static.yml/badge.svg)](https://github.com/KikeGonRam/KikeGonRam.github.io/actions/workflows/static.yml)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222?logo=githubpages&logoColor=white)

Sitio personal publicado en [kikegonram.github.io](https://kikegonram.github.io): perfil, experiencia, proyectos (con UrbanBlade como caso principal), certificaciones y un CV imprimible.

![Portada del portafolio](docs/capturas/portafolio-inicio.png)
![Sección de flujo de trabajo y proyecto principal](docs/capturas/portafolio-proyectos.png)

## Qué incluye

- Portada con terminal animada y una terminal interactiva (`modo_cli()`) que responde a comandos como `help` o `neofetch`.
- Secciones de experiencia, equipo, proyecto principal, proyectos públicos, stack y certificaciones.
- Tema oscuro y claro, navegación con indicador de sección y animaciones al hacer scroll.
- CV en [`cv.html`](cv.html) listo para imprimir, y en PDF (`Luis-Gonzalez-CV.pdf`).
- Contacto por `mailto:`: no hay servidor ni formularios que envíen datos.
- Metadatos para buscadores y redes (Open Graph, canonical, `sitemap.xml`, `robots.txt`).

## Estructura

```
index.html             Pagina principal (estilos y scripts incluidos)
cv.html                Curriculum para imprimir
caso-devsecops.html    Caso de estudio del laboratorio DevSecOps
Luis-Gonzalez-CV.pdf   CV descargable
images/                Foto y capturas de la app Android de UrbanBlade
robots.txt, sitemap.xml
scripts/check-site.py  Comprobaciones del sitio
.htmlvalidate.json     Reglas de validacion HTML y accesibilidad
docs/capturas/         Imagenes de este README
.github/workflows/     CI y despliegue
```

No hay dependencias ni paso de compilación: cada página es un único archivo HTML.

## Probar en local

```bash
python -m http.server 8000
```

Abre `http://localhost:8000`.

## Calidad

```bash
npx html-validate index.html cv.html caso-devsecops.html   # HTML y accesibilidad
python scripts/check-site.py           # rutas, sitemap, alt de imagenes y emojis
```

La CI (`ci.yml`) ejecuta esas comprobaciones, revisa la sintaxis de los scripts y verifica los enlaces externos cada lunes y en cada pull request. El despliegue (`static.yml`) publica en GitHub Pages solo los archivos del sitio al hacer push a `main`.

Más detalles de seguridad en [SECURITY.md](SECURITY.md).

## Contacto

[LinkedIn](https://www.linkedin.com/in/luisgonzalezramirez-dev) · [GitHub](https://github.com/KikeGonRam) · kikeramirez160418@gmail.com
