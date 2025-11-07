from flask import Flask
from config import Config
from models import db
from routes import bp
from flask_migrate import Migrate
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    migrate = Migrate(app, db)
    app.register_blueprint(bp)

    @app.route('/')
    def index():
        return {'message':'Inventory API'}

    return app

if __name__=='__main__':
    app = create_app()
    # create DB file and tables if not exist
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))


# from flask import Flask, request, jsonify
# from flask_cors import CORS

# app = Flask(__name__)
# CORS(app, resources={r"/*": {"origins": "*"}})


# products = []

# @app.route('/products', methods=['GET'])
# def get_products():
#     return jsonify(products)

# @app.route('/products', methods=['POST'])
# def add_product():
#     data = request.get_json()
#     products.append(data)
#     return jsonify({"message": "Product added successfully"})

# @app.route('/products/<sku>', methods=['DELETE'])
# def delete_product(sku):
#     global products
#     products = [p for p in products if str(p.get('sku')) != str(sku)]
#     return jsonify({"message": "Product deleted successfully"})



# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000, debug=True)
