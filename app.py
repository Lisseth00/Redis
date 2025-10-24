from flask import Flask
from controllers.producto_controller import producto_bp

app = Flask(__name__)
app.secret_key = 'clave_secreta'

# Registrar el Blueprint del controlador
app.register_blueprint(producto_bp)

if __name__ == "__main__":
    app.run(debug=True)
