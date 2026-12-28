# Como publicar la app gratis para usarla desde cualquier dispositivo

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
