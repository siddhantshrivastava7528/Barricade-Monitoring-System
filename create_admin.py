from app import create_app

from database.db import db

from database.user import User

app = create_app()

with app.app_context():

    cpf = input("CPF Number : ")

    username = input("Username : ")

    password = input("Password : ")

    email = input("Email : ")

    role = "Admin"

    department = "IT"

    section = "Administration"

    user = User.query.filter_by(
        cpf_number=cpf
    ).first()

    if user:

        print("User already exists.")

    else:

        user = User(

            cpf_number=cpf,

            username=username,

            email=email,

            role=role,

            department=department,

            section=section

        )

        user.set_password(password)

        db.session.add(user)

        db.session.commit()

        print("Admin Created Successfully.")