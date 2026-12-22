# Mámbolas · La moneda de canto

JRPG isekai en pixel art, 240×160, un solo HTML sin dependencias: `dist/mambolas.html` (doble clic, o `Jugar-Mambolas.command`).

| Tecla | Acción |
|---|---|
| Flechas / WASD | Moverse |
| Z / Espacio | A: hablar, aceptar |
| X / Retroceso | B: correr, volver |
| C | Poder de campo; leer pensamientos (con Nahuel, si sale el ojo) |
| Enter | Menú y guardar |
| M | Silenciar |

También con mando, y con los dedos: en móvil y tableta salen cruceta y botones, en vertical o en horizontal. `Jugar-en-el-movil.command` lo sirve por la wifi de casa y dice qué dirección abrir en el móvil.

## Construir

    clang -O3 -ffast-math -march=native -o build/horno tools/horno.c -lpthread
    python tools/hornear.py      # sprites, mapas, retratos (Python con numpy y Pillow)
    python tools/musica.py       # canciones (necesita ffmpeg)
    python build.py              # junta todo en dist/mambolas.html

## Probar

`node tools/prueba.mjs guion.mjs` abre el juego sin ventana. `tools/bot.js` juega solo cada capítulo: `BOT.juega(0..4)`.

## Dónde está cada cosa

- `src/01_nucleo.js` entrada, fuente, audio, corrutinas · `02_campo.js` mapas, diálogos, poderes · `03_batalla.js` combate, magias, estadísticas · `04_menu.js` · `05_guion.js` historia · `06_titulo.js` · `07_main.js`
- `tools/gente.py` personajes · `bichos.py` enemigos · `retratos.py` · `mundo.py` mapas · `musica.py`

## Portada
`src/06_titulo.js` (secuencia) y `tools/portada.py` (arte; se puede hornear una sola etapa: `portada.py heroes`). La moneda se lanza, cae de canto y se abre entre la azotea y el otro mundo; al empezar se entra por su agujero. En la portada vale cualquier tecla, clic o toque.
