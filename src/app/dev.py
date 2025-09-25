import os
import sys
from flask.cli import main

def run():
    os.environ["FLASK_APP"] = "app.app"
    os.environ["FLASK_ENV"] = "development"
    sys.argv = ["flask", "run"]
    main()
