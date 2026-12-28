from flask import *
from dotenv import *
load_dotenv()
import os
from blueprints.cloudflare.r2 import put_r2, get_r2
app = Flask(__name__)











if(__name__ == "__main__"):
    app.run(debug=True)