from flask import Flask
from app.views import bp  # Importing the blueprint

app = Flask(__name__)
app.register_blueprint(bp)
 
