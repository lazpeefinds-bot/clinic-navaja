import uuid
from flask import Flask, render_template, request, redirect, url_for, flash
from models.models import db, PetOwner, Veterinarian, Pet, Consultation
from sqlalchemy import func

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinic.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'navaja-secret'

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

# Veterinarian Routes
@app.route('/veterinarians')
def list_veterinarians():
    vets = Veterinarian.query.filter_by(is_deleted=False).all()
    return render_template('veterinarian.html', vets=vets, mode='list')

@app.route('/veterinarians/new', methods=['GET', 'POST'])
def create_veterinarian():
    if request.method == 'POST':
        vet_id = str(uuid.uuid4())
        new_vet = Veterinarian(
            vetID=vet_id,
            vetFName=request.form['fname'],
            vetLName=request.form['lname'],
            vetAddress=request.form['address'],
            vetSpecial=request.form['special']
        )
        db.session.add(new_vet)
        db.session.commit()
        flash('Veterinarian created successfully!', 'success')
        return redirect(url_for('list_veterinarians'))
    return render_template('veterinarian.html', mode='create')

@app.route('/veterinarians/search', methods=['POST'])
def search_veterinarian():
    search_term = request.form.get('search_term', '')
    vets = Veterinarian.query.filter(
        (Veterinarian.vetFName.contains(search_term) |
         Veterinarian.vetLName.contains(search_term) |
         Veterinarian.vetID.contains(search_term)) &
        (Veterinarian.is_deleted == False)
    ).all()
    return render_template('veterinarian.html', vets=vets, mode='list', search_term=search_term)

@app.route('/veterinarians/update/<vet_id>', methods=['GET', 'POST'])
def update_veterinarian(vet_id):
    vet = Veterinarian.query.get_or_404(vet_id)
    if request.method == 'POST':
        vet.vetFName = request.form['fname']
        vet.vetLName = request.form['lname']
        vet.vetAddress = request.form['address']
        vet.vetSpecial = request.form['special']
        db.session.commit()
        flash('Veterinarian updated successfully!', 'success')
        return redirect(url_for('list_veterinarians'))
    return render_template('veterinarian.html', vet=vet, mode='update')

@app.route('/veterinarians/delete/<vet_id>', methods=['POST'])
def delete_veterinarian(vet_id):
    vet = Veterinarian.query.get_or_404(vet_id)
    vet.is_deleted = True
    db.session.commit()
    flash('Veterinarian logically deleted successfully!', 'success')
    return redirect(url_for('list_veterinarians'))
#################################################################################

# PetOwner Routes
@app.route('/petowners')
def list_petowners():
    owners = PetOwner.query.filter_by(is_deleted=False).all()
    return render_template('pet_owner.html', owners=owners, mode='list')

@app.route('/petowners/new', methods=['GET', 'POST'])
def create_petowner():
    if request.method == 'POST':
        owner_id = str(uuid.uuid4())
        new_owner = PetOwner(
            petOwnerId=owner_id,
            petOwnerFName=request.form['fname'],
            petOwnerLName=request.form['lname'],
            petOwnerBDate=request.form['bdate'],
            petOwnerTellno=request.form['telno']
        )
        db.session.add(new_owner)
        db.session.commit()
        flash('Pet Owner created successfully!', 'success')
        return redirect(url_for('list_petowners'))
    return render_template('pet_owner.html', mode='create')

@app.route('/petowners/search', methods=['POST'])
def search_petowner():
    search_term = request.form.get('search_term', '')
    owners = PetOwner.query.filter(
        (PetOwner.petOwnerFName.contains(search_term) |
         PetOwner.petOwnerLName.contains(search_term) |
         PetOwner.petOwnerId.contains(search_term)) &
        (PetOwner.is_deleted == False)
    ).all()
    return render_template('pet_owner.html', owners=owners, mode='list', search_term=search_term)

@app.route('/petowners/update/<owner_id>', methods=['GET', 'POST'])
def update_petowner(owner_id):
    owner = PetOwner.query.get_or_404(owner_id)
    if request.method == 'POST':
        owner.petOwnerFName = request.form['fname']
        owner.petOwnerLName = request.form['lname']
        owner.petOwnerBDate = request.form['bdate']
        owner.petOwnerTellno = request.form['telno']
        db.session.commit()
        flash('Pet Owner updated successfully!', 'success')
        return redirect(url_for('list_petowners'))
    return render_template('pet_owner.html', owner=owner, mode='update')

@app.route('/petowners/delete/<owner_id>', methods=['POST'])
def delete_petowner(owner_id):
    owner = PetOwner.query.get_or_404(owner_id)
    owner.is_deleted = True
    db.session.commit()
    flash('Pet Owner logically deleted successfully!', 'success')
    return redirect(url_for('list_petowners'))
###############################################################################################
# Pet Routes
@app.route('/pets')
def list_pets():
    pets = Pet.query.filter_by(is_deleted=False).all()
    return render_template('pet.html', pets=pets, mode='list')

@app.route('/pets/new', methods=['GET', 'POST'])
def create_pet():
    if request.method == 'POST':
        pet_id = str(uuid.uuid4())
        new_pet = Pet(
            petID=pet_id,
            petName=request.form['name'],
            petBreed=request.form['breed'],
            petBDate=request.form['bdate'],
            petOwnerId=request.form['owner']
        )
        db.session.add(new_pet)
        db.session.commit()
        flash('Pet created successfully!', 'success')
        return redirect(url_for('list_pets'))
    owners = PetOwner.query.filter_by(is_deleted=False).all()
    return render_template('pet.html', owners=owners, mode='create')

@app.route('/pets/search', methods=['POST'])
def search_pet():
    search_term = request.form.get('search_term', '')
    pets = Pet.query.filter(
        (Pet.petName.contains(search_term) | Pet.petID.contains(search_term)) &
        (Pet.is_deleted == False)
    ).all()
    return render_template('pet.html', pets=pets, mode='list', search_term=search_term)

@app.route('/pets/update/<pet_id>', methods=['GET', 'POST'])
def update_pet(pet_id):
    pet = Pet.query.get_or_404(pet_id)
    if request.method == 'POST':
        pet.petName = request.form['name']
        pet.petBreed = request.form['breed']
        pet.petBDate = request.form['bdate']
        pet.petOwnerId = request.form['owner']
        db.session.commit()
        flash('Pet updated successfully!', 'success')
        return redirect(url_for('list_pets'))
    owners = PetOwner.query.filter_by(is_deleted=False).all()
    return render_template('pet.html', pet=pet, owners=owners, mode='update')

@app.route('/pets/delete/<pet_id>', methods=['POST'])
def delete_pet(pet_id):
    pet = Pet.query.get_or_404(pet_id)
    pet.is_deleted = True
    db.session.commit()
    flash('Pet logically deleted successfully!', 'success')
    return redirect(url_for('list_pets'))
###############################################################################################

# Consultation Routes
@app.route('/consultations')
def list_consultations():
    consultations = Consultation.query.filter_by(is_deleted=False).order_by(Consultation.consultDate.desc()).all()
    return render_template('consultation.html', consultations=consultations, mode='list')

@app.route('/consultations/new', methods=['GET', 'POST'])
def create_consultation():
    if request.method == 'POST':
        consult_id = str(uuid.uuid4())
        new_consultation = Consultation(
            consultID=consult_id,
            petID=request.form['pet'],
            vetID=request.form['vet'],
            consultDate=request.form['date'],
            diagnoses=request.form['diagnoses'],
            prescription=request.form['prescription']
        )
        db.session.add(new_consultation)
        db.session.commit()
        flash('Consultation created successfully!', 'success')
        return redirect(url_for('list_consultations'))
    pets = Pet.query.filter_by(is_deleted=False).all()
    vets = Veterinarian.query.filter_by(is_deleted=False).all()
    return render_template('consultation.html', pets=pets, vets=vets, mode='create')

@app.route('/consultations/search', methods=['POST'])
def search_consultation():
    search_term = request.form.get('search_term', '')
    consultations = Consultation.query.join(Pet).join(Veterinarian).filter(
        (Pet.petName.contains(search_term) |
         Veterinarian.vetFName.contains(search_term) |
         Veterinarian.vetLName.contains(search_term) |
         Consultation.consultID.contains(search_term)) &
        (Consultation.is_deleted == False)
    ).all()
    return render_template('consultation.html', consultations=consultations, mode='list', search_term=search_term)

@app.route('/consultations/update/<consult_id>', methods=['GET', 'POST'])
def update_consultation(consult_id):
    consultation = Consultation.query.get_or_404(consult_id)
    if request.method == 'POST':
        consultation.petID = request.form['pet']
        consultation.vetID = request.form['vet']
        consultation.consultDate = request.form['date']
        consultation.diagnoses = request.form['diagnoses']
        consultation.prescription = request.form['prescription']
        db.session.commit()
        flash('Consultation updated successfully!', 'success')
        return redirect(url_for('list_consultations'))
    pets = Pet.query.filter_by(is_deleted=False).all()
    vets = Veterinarian.query.filter_by(is_deleted=False).all()
    return render_template('consultation.html', consultation=consultation, pets=pets, vets=vets, mode='update')

@app.route('/consultations/delete/<consult_id>', methods=['POST'])
def delete_consultation(consult_id):
    consultation = Consultation.query.get_or_404(consult_id)
    consultation.is_deleted = True
    db.session.commit()
    flash('Consultation logically deleted successfully!', 'success')
    return redirect(url_for('list_consultations'))
###############################################################################################

# Inquiry Routes
@app.route('/inquiry', methods=['GET', 'POST'])
def inquiry():
    results = {}
    if request.method == 'POST':
        query_type = request.form.get('query_type')

        if query_type == 'vets_by_specialization':
            specialization = request.form.get('specialization')
            # Base query for vets
            base_query = Veterinarian.query.filter(
                Veterinarian.vetSpecial.contains(specialization),
                Veterinarian.is_deleted == False
            )
            # Get both count and data
            count = base_query.count()
            data = base_query.all()
            results = {'title': f"Vets with specialization '{specialization}'", 'count': count, 'data': data, 'query_type': query_type}

        elif query_type == 'consultations_by_pet':
            pet_id = request.form.get('pet_id')
            # Base query for consultations
            base_query = Consultation.query.filter(
                Consultation.petID == pet_id,
                Consultation.is_deleted == False
            )
            # Get both count and data
            count = base_query.count()
            data = base_query.all()
            results = {'title': f"Consultations for Pet ID '{pet_id}'", 'count': count, 'data': data, 'query_type': query_type}

        elif query_type == 'consultations_by_owner':
            owner_id = request.form.get('owner_id')
            # Base query joining Pet
            base_query = Consultation.query.join(Pet).filter(
                Pet.petOwnerId == owner_id,
                Consultation.is_deleted == False
            )
            # Get both count and data
            count = base_query.count()
            data = base_query.all()
            results = {'title': f"Consultations for Pet Owner ID '{owner_id}'", 'count': count, 'data': data, 'query_type': query_type}

        elif query_type == 'consultations_by_vet':
            vet_id = request.form.get('vet_id')
            # Base query for consultations
            base_query = Consultation.query.filter(
                Consultation.vetID == vet_id,
                Consultation.is_deleted == False
            )
            # Get both count and data
            count = base_query.count()
            data = base_query.all()
            results = {'title': f"Consultations for Vet ID '{vet_id}'", 'count': count, 'data': data, 'query_type': query_type}

        elif query_type == 'consultations_by_date_range':
            start_date = request.form.get('start_date')
            end_date = request.form.get('end_date')
            # Base query for consultations
            base_query = Consultation.query.filter(
                Consultation.consultDate.between(start_date, end_date),
                Consultation.is_deleted == False
            )
            # Get both count and data
            count = base_query.count()
            data = base_query.all()
            results = {'title': f"Consultations between {start_date} and {end_date}", 'count': count, 'data': data, 'query_type': query_type}

    return render_template('inquiry.html', results=results)
###############################################################################################

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)