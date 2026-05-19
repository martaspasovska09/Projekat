"""Functions handling API endpoints for the Udomi Ljubimca application."""

import database
import models


def _pet_to_dict(pet):
    return {
        "id": pet.id,
        "ime": pet.ime,
        "vrsta": pet.vrsta,
        "slika": pet.slika,
        "opis": pet.opis,
    }


def getPets():
    pets = models.Pet.query.all()
    return [_pet_to_dict(pet) for pet in pets]


def createPet(body):
    pet = models.Pet(
        ime=body["ime"],
        vrsta=body["vrsta"],
        slika=body.get("slika"),
        opis=body.get("opis"),
    )
    database.db.session.add(pet)
    database.db.session.commit()
    return _pet_to_dict(pet), 201


def getPetById(id):
    pet = models.Pet.query.filter_by(id=id).first()
    if pet is None:
        return ("Pet not found.", 404)
    return _pet_to_dict(pet)


def updatePetById(body, id):
    pet = models.Pet.query.filter_by(id=id).first()
    if pet is None:
        return ("Pet not found.", 404)
    if "ime" in body:
        pet.ime = body["ime"]
    if "vrsta" in body:
        pet.vrsta = body["vrsta"]
    if "slika" in body:
        pet.slika = body["slika"]
    if "opis" in body:
        pet.opis = body["opis"]
    database.db.session.commit()
    return _pet_to_dict(pet)


def removePetById(id):
    pet = models.Pet.query.filter_by(id=id).first()
    if pet is None:
        return ("Pet not found.", 404)
    database.db.session.delete(pet)
    database.db.session.commit()
    return ("Pet deleted.", 200)
