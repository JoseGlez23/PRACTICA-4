from flask import Flask

app = Flask(__name__)

@app.route('/')
def hola_mundo():
    return '¡Hola! Mi pipeline de DevOps funciona correctamente.'

@app.route('/adios')
def adios():
    return '¡Adiós! Gracias por visitar mi aplicación.'

@app.route('/developer')
def adios():
    return '¡Hola! Es hora de desarrollar la aplicacion.'

@app.route('/again')
def adios():
    return '¡Hola! He vuelto baby.'

@app.route('/againNew')
def adios():
    return 'Ya estuvo bueno la cosa pue.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)