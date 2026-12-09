# Ejemplo de conexión

Esta guía muestra cómo probar una conexión de la aplicación Flask con PostgreSQL. La conexión se intenta cuando se envía el formulario desde la página de inicio; no se ejecuta automáticamente al arrancar Flask.

## 1. Instalar los paquetes necesarios

Desde la terminal del proyecto, instala el controlador de PostgreSQL y el lector de archivos `.env`:

```powershell
pip install "psycopg[binary]" python-dotenv
```

## 2. Guardar los datos de conexión

Crea un archivo llamado `.env` en la carpeta raíz del proyecto, al mismo nivel que `server.py`:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=nombre_de_tu_base
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
```

Reemplaza cada valor:

- `DB_HOST`: `localhost` si PostgreSQL está instalado en esta computadora; si está en otro servidor, usa su dirección o nombre de host.
- `DB_PORT`: puerto de PostgreSQL. Normalmente es `5432`.
- `DB_NAME`: nombre de la base de datos que ya creaste.
- `DB_USER`: usuario de PostgreSQL con permiso para conectarse a esa base.
- `DB_PASSWORD`: contraseña de ese usuario.

No escribas estos datos directamente en el código ni compartas el archivo `.env`. Para evitar subirlo a Git, verifica que `.gitignore` en la raíz del proyecto contenga:

```gitignore
.env
```

## 3. Código que realiza la conexión

La clase de conexión va en `templates/modelo/conexion/conexionbd.py`. Este proyecto ya tiene allí una clase `ConexionBD` que lee las variables anteriores y abre la conexión con `psycopg`.

La parte esencial de esa conexión es:

```python
load_dotenv(override=True)

conexion = psycopg.connect(
    host=os.environ["DB_HOST"],
    port=os.environ.get("DB_PORT", "5432"),
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
)
```

`host`, `port`, `dbname`, `user` y `password` corresponden a los campos definidos en `.env`.

## 4. Ruta de Flask que la prueba

En `server.py`, la ruta debe recibir el formulario y llamar a `ConexionBD`. El proyecto ya contiene una ruta `/conectar_bd`; una versión que también cierra la conexión después de probarla es:

```python
@app.route('/conectar_bd', methods=['POST'])
def conectar_bd():
    conexion = ConexionBD()
    try:
        if conexion.conectar():
            return render_template(
                'index.html',
                titulo='Home',
                mensaje='Conexión a PostgreSQL exitosa'
            )

        return render_template(
            'errorbd.html',
            titulo='Error',
            mensaje='No se pudo conectar a la base de datos'
        )
    finally:
        conexion.desconectar()
```

El `finally` cierra la conexión tanto si se pudo conectar como si hubo un error.

## 5. Botón para iniciar la prueba

Dentro del bloque `{% block content %}` de `templates/index.html`, agrega este formulario:

```html
<form action="{{ url_for('conectar_bd') }}" method="POST">
    <button type="submit" class="btn btn-primary">
        Probar conexión a PostgreSQL
    </button>
</form>
```

## 6. Probarlo

1. Asegúrate de que el servicio de PostgreSQL esté iniciado y que los valores de `.env` sean correctos.
2. Ejecuta `python server.py` desde la carpeta del proyecto.
3. Abre `http://localhost:5050/` en el navegador y pulsa **Probar conexión a PostgreSQL**.
4. Si falla, revisa el mensaje en la terminal donde ejecutaste Flask y confirma los datos de `.env` y los permisos del usuario.

Esta prueba solo verifica que se puede abrir la conexión; no consulta ni modifica tablas.
