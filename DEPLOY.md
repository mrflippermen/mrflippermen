# Mantenimiento del perfil de FLIPPERMEN

GitHub muestra el README de la rama principal de este repositorio en el [perfil de Esteban](https://github.com/mrflippermen). La publicación usa archivos locales. No requiere GitHub Actions, servicios de estadísticas ni fuentes remotas.

## Actualizar la portada

Edita `design/banner.svg.in` y ejecuta desde la raíz del repositorio con Python 3.8 o posterior.

```bash
python3 design/build.py
git diff --stat
```

Incluye en el mismo commit la plantilla, las fuentes que cambiaste y las dos salidas generadas.

- `assets/profile.svg` es la portada predeterminada de 1200 × 420.
- `assets/mobile.svg` usa una composición de 955 × 420. El elemento `picture` la selecciona en pantallas de hasta 540 px. Si el cliente omite la selección, queda la portada predeterminada.

El generador incrusta el retrato y el delfín en cada SVG. La animación CSS solo se activa con `prefers-reduced-motion: no-preference`. El nombre y el rol permanecen visibles en el primer fotograma.

Abre los dos SVG en un navegador y revisa el README a 320, 375 y 880 px. Comprueba que el texto se lea sin desplazamiento horizontal y que el retrato no invada el nombre. Si la foto cambia, ajusta la silueta `#cut` y la posición del grupo que contiene el retrato. El recorte actual usa coordenadas de 480 × 720.

## Recursos y datos

Las imágenes proceden del [portafolio de Esteban Jiménez](https://mrflippermen.github.io/es/about/). Las copias del repositorio permiten reconstruir la portada sin conexión.

- [Retrato](https://mrflippermen.github.io/_art/12280f1c09cefd7e.webp) en `design/esteban.webp`.
- [Delfín](https://mrflippermen.github.io/favicon.png) en `design/dolphin.png`.
- [Emblema de diciembre de 2026](https://mrflippermen.github.io/_art/4e92e2d48aa1de38.webp) en `assets/htb-2026.webp`. Se muestra directamente en el README.

El puesto de Hack The Box es un logro fechado. Al actualizarlo, cambia la fecha, el texto, el emblema y su descripción alternativa juntos. Los archivos anteriores `banner.gif`, `dark.svg`, `light.svg` y `assets/portrait-src.png` se conservan por compatibilidad. El perfil ya no los carga.

## Avatar y tipografía

El [avatar del delfín](assets/FLIPPERMEN.jpg) es un JPEG cuadrado de 1254 px. Se puede usar en [los ajustes del perfil](https://github.com/settings/profile). Es independiente del README y no se descarga cuando alguien lee el perfil.

Los encabezados de proyectos y competencias viven en `assets/proyectos.svg` y `assets/competencias.svg`. La franja de herramientas está en `assets/tools.svg` y `assets/tools-mobile.svg`. El README selecciona la versión de dos filas hasta 650 px. Los cuatro SVG son autónomos, con texto convertido en trazados e iconos incrustados. Si cambias un título o una herramienta, actualiza el texto alternativo en el README. El generador de la portada solo modifica `profile.svg` y `mobile.svg`.

### Créditos

- [Barlow Condensed ExtraBold Italic](https://github.com/google/fonts/tree/main/ofl/barlowcondensed) de Jeremy Tribby y colaboradores. [Licencia SIL OFL](design/licenses/Barlow-OFL.txt).
- [Simple Icons](https://github.com/simple-icons/simple-icons) para Hack The Box y Burp Suite. El icono clásico de Docker procede de [v13.21.0](https://github.com/simple-icons/simple-icons/blob/13.21.0/icons/docker.svg). [CC0](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md).
- [Caido](https://caido.io/images/logo.color.96.webp) para su emblema.
- [Devicon](https://github.com/devicons/devicon) para Python y Elasticsearch. [Licencia MIT](design/licenses/Devicon-MIT.txt).

Las marcas identifican plataformas y herramientas. Pertenecen a sus respectivos titulares.
