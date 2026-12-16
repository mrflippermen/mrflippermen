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
