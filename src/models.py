from database import db


class Pet(db.Model):
    __tablename__ = "pet"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ime = db.Column(db.String(128), nullable=False)
    vrsta = db.Column(db.String(128), nullable=False)
    slika = db.Column(db.String(512), nullable=True)
    opis = db.Column(db.Text, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "vrsta": self.vrsta,
            "slika": self.slika,
            "opis": self.opis,
        }

    @classmethod
    def from_dict(cls, ime, vrsta, slika=None, opis=None):
        return cls(
            ime=ime,
            vrsta=vrsta,
            slika=slika,
            opis=opis,
        )
