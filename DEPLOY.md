# Como publicar la app gratis para usarla desde cualquier dispositivo

## Opcion recomendada: Render (mas simple, deploy automatico desde GitHub)

Esto es lo mas parecido a "apretar un boton": conectas tu repo de GitHub una
sola vez y Render arma todo solo (lee el archivo `render.yaml` que ya esta
en el repo). Cada vez que se actualice el codigo en GitHub, Render lo
redespliega solo, sin que tengas que tocar nada.

### Pasos

1. Anda a https://render.com y registrate con **"Sign up with GitHub"**
   (entras con tu cuenta de GitHub, no hace falta otra contrasena).
2. Autoriza a Render a ver tus repos (podes limitarlo solo al repo
   `EnglishCourse` si te lo ofrece).
3. En el dashboard de Render, click en **"New +"** (arriba a la derecha) ->
   **"Blueprint"**.
4. Elegi el repo `ServiciosGeneralesAssistant/EnglishCourse`.
5. Render va a leer el archivo `render.yaml` y mostrarte el servicio
   `ingles-fluido` ya configurado (plan Free, Python). Click **"Apply"** /
   **"Create New Resources"**.
6. Esperar unos minutos mientras hace el primer build (vas a ver logs en
   vivo, como una consola).
7. Cuando termine, arriba te da una URL publica tipo:
   ```
   https://ingles-fluido.onrender.com
   ```
   Esa es tu app, abrila desde cualquier dispositivo.

### Avisos honestos sobre el plan gratis de Render

- **Se "duerme" por inactividad**: si nadie la visita por un rato, el
  servidor se apaga solo. La primera vez que la abris despues de eso,
  tarda unos 30-50 segundos en "despertar" (se ve una pantalla en blanco
  o cargando, es normal, solo esperar).
- **El progreso (racha, XP, nivel) vive en el disco del servidor**, que en
  el plan gratis no esta 100% garantizado a largo plazo: se mantiene
  mientras el servicio siga activo normalmente, pero si en algun momento
  yo actualizo el codigo y hay que redesplegar, el progreso se reinicia
  (vuelve a sembrar las 116 frases desde cero). No va a pasar seguido,
  pero es la unica forma de que esto sea 100% gratis sin complicarse con
  bases de datos externas.

## Alternativa: PythonAnywhere (mas manual, pero con disco mas estable)

Si en algun momento queres mas estabilidad de almacenamiento y no te
molesta la configuracion manual (consola Bash, archivo WSGI), esta la
opcion de PythonAnywhere, mas abajo en este documento.

---

# Guia PythonAnywhere (opcion alternativa)

Esto usa **GitHub** (para guardar el codigo) + **PythonAnywhere** (hosting
gratis de por vida, sin tarjeta de credito, con almacenamiento persistente
para que tu progreso no se borre). Resultado final: una URL publica tipo
`https://tuusuario.pythonanywhere.com` que abris desde el celular, otra PC,
donde sea, sin VPN ni estar en la misma red.

Hay 2 pasos que **solo vos podes hacer** porque piden verificacion de
email/cuenta. El resto lo hago yo. Total: ~15-20 minutos la primera vez.

## Paso 1 (vos): crear el repo en GitHub

1. Anda a https://github.com/new
2. Nombre sugerido: `ingles-fluido` (puede ser privado o publico, da igual).
3. **NO** marques "Initialize with README" (ya tenemos commits locales).
4. Click "Create repository" y pasame la URL que te da (algo como
   `https://github.com/tuusuario/ingles-fluido.git`).

Cuando me la pases, yo agrego el remoto y subo todo el codigo.

## Paso 2 (vos): crear cuenta gratis en PythonAnywhere

1. Anda a https://www.pythonanywhere.com/registration/register/beginner/
2. Creas una cuenta "Beginner" (gratis, sin tarjeta).
3. Confirmas el email.

Avisame tu **username de PythonAnywhere** (el que elegiste al registrarte,
va a ser parte de tu URL final).

## Paso 3 (vos, con mi ayuda paso a paso): desplegar

Una vez que tengas la cuenta, en PythonAnywhere:

1. Abrir una consola **Bash** (Dashboard -> New console -> Bash).
2. Clonar tu repo:
   ```
   git clone https://github.com/tuusuario/ingles-fluido.git
   cd ingles-fluido
   ```
3. Crear el entorno virtual e instalar dependencias:
   ```
   mkvirtualenv --python=python3.10 inglesfluido-env
   pip install -r requirements.txt
   ```
4. Inicializar la base de datos (siembra las 116 frases):
   ```
   python init_db.py
   ```
5. Ir a la pestana **Web** del dashboard -> "Add a new web app" ->
   "Manual configuration" -> elegir Python 3.10.
6. En "Virtualenv", poner la ruta: `/home/tuusuario/.virtualenvs/inglesfluido-env`
7. En "Code" -> "WSGI configuration file", abrir el archivo y reemplazar
   TODO su contenido por esto (ajustando `tuusuario`):
   ```python
   import sys
   path = '/home/tuusuario/ingles-fluido'
   if path not in sys.path:
       sys.path.insert(0, path)

   from wsgi import application
   ```
8. Click el boton verde **Reload** arriba de la pagina Web.
9. Abrir `https://tuusuario.pythonanywhere.com` desde cualquier dispositivo.

## Como actualizar la app despues de cambios

Cada vez que yo cambie algo del codigo:

1. Yo hago `git push` al repo de GitHub.
2. Vos (en la consola Bash de PythonAnywhere):
   ```
   cd ingles-fluido
   git pull
   ```
3. Pestana Web -> boton **Reload**.

Listo, cambios en vivo. No hay despliegue automatico (ese es el unico
"costo" de que sea 100% gratis y sin tarjeta), pero son 3 comandos.

## Por que no usamos Render/Vercel/Railway

Esos servicios tienen deploy automatico desde GitHub (mas comodo), pero
su plan gratis no incluye disco persistente: cada vez que el servidor se
reinicia (pasa seguido, duermen por inactividad), **se borraria tu
progreso** (nivel, racha, XP). PythonAnywhere free si tiene almacenamiento
persistente real, por eso lo elegimos para esta app.
