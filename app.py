from flask import Flask
from routes.employee_routes import employee_bp
from routes.goodie_routes import goodie_bp
from routes.distribution_routes import distribution_bp

app = Flask(__name__)

app.register_blueprint(employee_bp)
app.register_blueprint(goodie_bp)
app.register_blueprint(distribution_bp)

@app.route("/")
def home():
    return {"message": "Goodie Distribution API is running"}

if __name__ == "__main__":
    app.run(debug=True)
