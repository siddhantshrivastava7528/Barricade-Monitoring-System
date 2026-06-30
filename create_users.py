from app import create_app

from database.db import db
from database.user import User


app = create_app()

users = [

    {
        "cpf": "987654",
        "name": "Rahul"
    },

    {
        "cpf": "987655",
        "name": "Mohit"
    },

    {
        "cpf": "987656",
        "name": "Amit"
    }

]


with app.app_context():

    for u in users:

        # Skip if user already exists
        existing = User.query.filter_by(
            cpf_number=u["cpf"]
        ).first()

        if existing:
            print(f'{u["name"]} already exists.')
            continue

        user = User(

            cpf_number=u["cpf"],

            username=u["name"],

            email=f'{u["name"].lower()}@ongc.co.in',

            mobile="9999999999",

            designation="Engineer",

            department="Production",

            section="Field",

            role="Committee",

            is_active=True

        )

        user.set_password("123456")

        db.session.add(user)

    db.session.commit()

print("Done.")