# Graduación Club 365 · Feminario

Página de entrega de diplomas para las graduadas del Club 365.

**Cómo funciona**
1. Cada graduada recibe un link personal (`…/#d-<nombre en hex>`). No tiene que escribir nada: la página la saluda por su nombre y le entrega un pergamino que se desenrolla al tocarlo.
2. El diploma es el diseño original de Feminario, con *Construyó su autonomía económica en el Club 365 de Feminario* (sin rayas de firma: nombre y cargo de Andrea y Tina), la frase “Porque una economía que nos excluye, es una economía incompleta.” y un círculo para la foto debajo de CERTIFICA A.
3. Sube su foto y la acomoda en el círculo. Lo que ve es exactamente lo que descarga.
4. Dos botones: **Descargar diploma** (PDF tamaño carta horizontal, con su foto) y **Publicar en LinkedIn** (texto listo; copia el link de Feminario para el primer comentario).
5. Al tocar cualquiera de los dos aparece la escena *Graduación Club 365*: su foto con birrete animado, confeti y Andrea y Tina celebrando al lado.

Sin link personal la página no muestra ningún diploma: pide abrir el link que llegó por WhatsApp o correo.

**Editar**
- Diseño y lógica: `template.html` (el diploma se dibuja en canvas: lo que se ve es lo que se descarga).
- Frase del diploma: constante `FRASE` en `template.html`.
- Generar `index.html` con las imágenes incrustadas: edita `build.py` para que apunte a `assets/` y corre `python3 build.py`.

No se guarda ningún dato: la foto nunca sale del navegador de la graduada.

**Mensajes personales**
Cada graduada ve, debajo de la escena final, el mensaje que Feminario escribió para ella. Los mensajes están cifrados (AES-GCM) en `assets/mensajes.json`: la llave de cada uno viaja solo en su link personal (`#d-<nombre>-<llave>`), así que nadie puede leer los mensajes de las demás desde el código. Las llaves no están en este repo.

**Fotos guardadas**
Al confirmar su foto, la página la sube a un Worker de Cloudflare (`graduacion-fotos`, almacenamiento KV). Se guarda con una huella derivada de la llave del link personal, así que solo quien tiene su link puede leerla o cambiarla, y la ve desde cualquier dispositivo. El panel de seguimiento (`graduacion-panel`) está protegido con contraseña y no se publica en este repo.
