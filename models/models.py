from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class PetOwner(db.Model):
    __tablename__ = 'PetOwner'
    petOwnerId = db.Column(db.Text, primary_key=True)
    petOwnerFName = db.Column(db.Text, nullable=False)
    petOwnerLName = db.Column(db.Text, nullable=False)
    petOwnerBDate = db.Column(db.Text)
    petOwnerTellno = db.Column(db.Text)
    is_deleted = db.Column(db.Boolean, default=False)


class Veterinarian(db.Model):
    __tablename__ = 'Veterinarian'
    vetID = db.Column(db.Text, primary_key=True)
    vetFName = db.Column(db.Text, nullable=False)
    vetLName = db.Column(db.Text, nullable=False)
    vetAddress = db.Column(db.Text)
    vetSpecial = db.Column(db.Text)
    is_deleted = db.Column(db.Boolean, default=False)

class Pet(db.Model):
    __tablename__ = 'Pet'
    petID = db.Column(db.Text, primary_key=True)
    petName = db.Column(db.Text, nullable=False)
    petBreed = db.Column(db.Text)
    petBDate = db.Column(db.Text)
    petOwnerId = db.Column(db.Text, db.ForeignKey('PetOwner.petOwnerId'))
    is_deleted = db.Column(db.Boolean, default=False)

    owner = db.relationship('PetOwner', backref=db.backref('pets', lazy=True))

class Consultation(db.Model):
    __tablename__ = 'Consultation'
    consultID = db.Column(db.Text, primary_key=True)
    petID = db.Column(db.Text, db.ForeignKey('Pet.petID'))
    vetID = db.Column(db.Text, db.ForeignKey('Veterinarian.vetID'))
    consultDate = db.Column(db.Text)
    diagnoses = db.Column(db.Text)
    prescription = db.Column(db.Text)
    is_deleted = db.Column(db.Boolean, default=False)

    pet = db.relationship('Pet', backref=db.backref('consultations', lazy=True))
    veterinarian = db.relationship('Veterinarian', backref=db.backref('consultations', lazy=True))