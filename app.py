
from flask import Flask
from Router.test_router import test_bp
from Router.carga_router import carga_bp

app = Flask(__name__)
app.register_blueprint(test_bp)
app.register_blueprint(carga_bp)

if __name__ == '__main__':
    app.run(debug=True)
