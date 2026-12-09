from flask import Flask, render_template
from templates.modelo.conexion.conexionbd import ConexionBD

app = Flask(__name__)


@app.route('/')
@app.route('/home')
def home():
    return render_template('index.html', titulo='Home', mensaje='Bienvenido a la página de inicio de UDL-ICO')


@app.route('/servicios')
def servicios():
    return render_template('servicios.html', titulo='Servicios', mensaje='Servicios ofrecidos')


@app.route('/contacto')
def contacto():
    return render_template('contactos.html', titulo='Contacto', mensaje='Contáctanos para más información')


@app.route('/productos')
def productos():
    return render_template('productos.html', titulo='Productos', mensaje='Productos disponibles')


@app.route('/conectar_bd', methods=['POST'])
def conectar_bd():
    if ConexionBD().conectar():
        return render_template(
            'index.html',
            titulo='Home',
            mensaje='Bienvenido a la página de inicio'
        )
    else:
        return render_template(
            'errorbd.html',
            titulo='Error',
            mensaje='No se pudo conectar a la base de datos'
        )


if __name__ == '__main__':
    app.run(debug=True, port=5050)