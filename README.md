# Graduación Club 365 · Feminario

Página de entrega de diplomas para las graduadas del Club 365.

**Cómo funciona**
1. Cada graduada recibe un link personal (`…/#d-<nombre en hex>`). La página la saluda por su nombre y le entrega un sobre sellado.
2. Al abrirlo aparece su diploma: *Construyó su autonomía económica* + una frase de Feminario.
3. Sube su foto, la acomoda en el círculo y se pone toga y birrete (animados, con confeti).
4. Descarga el PNG (2200×1700) y lo publica en LinkedIn con el texto sugerido ya escrito.

Si alguien abre la página sin link personal, escribe su nombre y obtiene el mismo diploma.

**Editar**
- Diseño y lógica: `template.html` (el diploma se dibuja en canvas: lo que se ve es lo que se descarga).
- Frases: arreglo `FRASES` en `template.html`.
- Generar `index.html` con las imágenes incrustadas: edita `build.py` para que apunte a `assets/` y corre `python3 build.py`.

No se guarda ningún dato: la foto nunca sale del navegador de la graduada.
