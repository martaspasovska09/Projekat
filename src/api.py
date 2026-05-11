"""Functions handling API endpoints for the Udomi Ljubimca application."""

import database
import models


def getPets():
    pets = models.Pet.query.all()
    return [pet.to_dict() for pet in pets]


def createPet(body):
    pet = models.Pet.from_dict(**body)
    database.db.session.add(pet)
    database.db.session.commit()
    return pet.to_dict(), 201


def getPetById(id):
    pet = models.Pet.query.filter_by(id=id).first()
    if pet is None:
        return ("Pet not found.", 404)
    return pet.to_dict()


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
    return pet.to_dict()


def removePetById(id):
    pet = models.Pet.query.filter_by(id=id).first()
    if pet is None:
        return ("Pet not found.", 404)
    database.db.session.delete(pet)
    database.db.session.commit()
    return ("Pet deleted.", 200)
