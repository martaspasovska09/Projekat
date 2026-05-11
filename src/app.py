import os
import connexion # type: ignore
from flask import redirect # type: ignore
import database
import models

app = connexion.FlaskApp(__name__, specification_dir=os.path.dirname(__file__))

database_url = os.environ.get(
    "DATABASE_URL",
    "sqlite:///" + os.path.join(os.path.dirname(__file__), "petapi.db"),
)
app.app.config["SQLALCHEMY_DATABASE_URI"] = database_url
database.db.init_app(app.app)
with app.app.app_context():
    database.db.create_all()

app.add_api(
    "petapi.yaml",
    arguments={"title": "Udomi Ljubimca API"},
    strict_validation=True,
    swagger_ui=True,
)

@app.app.route("/")
def home():
    return redirect("/api/ui/")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
