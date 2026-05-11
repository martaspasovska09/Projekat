import os
import connexion # type: ignore
from flask import redirect # type: ignore

app = connexion.App(__name__, specification_dir=os.path.dirname(__file__))
app.add_api('petapi.yaml', arguments={'title': 'Udomi Ljubimca API'}, swagger_ui=True)

@app.route('/')
def home():
    return redirect("/api/ui/")

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001)
