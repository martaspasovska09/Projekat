import os
from open_alchemy import init_yaml
from database import db

init_yaml(os.path.join(os.path.dirname(__file__), "petapi.yaml"), base=db.Model)
from open_alchemy.models import Pet  # noqa: E402, F401
