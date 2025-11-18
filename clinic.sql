CREATE TABLE PetOwner (
    petOwnerId TEXT PRIMARY KEY,
    petOwnerFName TEXT NOT NULL,
    petOwnerLName TEXT NOT NULL,
    petOwnerBDate TEXT,
    petOwnerTellno TEXT,
    is_deleted BOOLEAN DEFAULT FALSE
);

CREATE TABLE Veterinarian (
    vetID TEXT PRIMARY KEY,
    vetFName TEXT NOT NULL,
    vetLName TEXT NOT NULL,
    vetAddress TEXT,
    vetSpecial TEXT,
    is_deleted BOOLEAN DEFAULT FALSE
);

CREATE TABLE Pet (
    petID TEXT PRIMARY KEY,
    petName TEXT NOT NULL,
    petBreed TEXT,
    petBDate TEXT,
    petOwnerId TEXT,
    is_deleted BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (petOwnerId) REFERENCES PetOwner(petOwnerId)
);

CREATE TABLE Consultation (
    consultID TEXT PRIMARY KEY,
    petID TEXT,
    vetID TEXT,
    consultDate TEXT,
    diagnoses TEXT,
    prescription TEXT,
    is_deleted BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (petID) REFERENCES Pet(petID),
    FOREIGN KEY (vetID) REFERENCES Veterinarian(vetID)
);