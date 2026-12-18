# Graduación Club 365 · Feminario

Página de entrega de diplomas para las graduadas del Club 365.

**Cómo funciona**
1. Cada graduada recibe un link personal (`…/#d-<nombre en hex>`). La página la saluda por su nombre y le muestra su diploma.
2. El diploma es el diseño original de Feminario, con *Construyó su autonomía económica*, una frase de Feminario y un círculo para la foto entre las dos firmas.
3. Sube su foto y la acomoda en el círculo. Lo que ve es exactamente lo que descarga.
4. Dos botones: **Descargar diploma** (PNG 2200×1700) y **Publicar en LinkedIn** (texto listo; copia el link de Feminario para el primer comentario).
5. Al tocar cualquiera de los dos aparece la escena *Graduación Club 365*: su foto con toga y birrete animados, confeti y su diploma al lado. Esa imagen también se puede guardar.

Si alguien abre la página sin link personal, escribe su nombre y obtiene el mismo diploma.

**Editar**
- Diseño y lógica: `template.html` (el diploma se dibuja en canvas: lo que se ve es lo que se descarga).
- Frases: arreglo `FRASES` en `template.html` (a cada graduada le toca una fija según su nombre).
- Generar `index.html` con las imágenes incrustadas: edita `build.py` para que apunte a `assets/` y corre `python3 build.py`.

No se guarda ningún dato: la foto nunca sale del navegador de la graduada.
