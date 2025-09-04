from app import createApp
from models import db
from flask_security import SQLAlchemyUserDatastore, hash_password

app = createApp()

with app.app_context():

    db.create_all()

    data_store : SQLAlchemyUserDatastore = app.security.datastore

    data_store.find_or_create_role(name = "admin")
    data_store.find_or_create_role(name = "professional")
    data_store.find_or_create_role(name = "customer")

    if (not data_store.find_user(email = "admin@study.iitm.ac.in")):
        data_store.create_user(username = "admin", email = "admin@study.iitm.ac.in", password = hash_password("admin@pass"), roles = ["admin"])

    if (not data_store.find_user(email = "cust@study.iitm.ac.in")):
        data_store.create_user(username = "cust", email = "cust@study.iitm.ac.in", password = hash_password("cust@pass"), roles = ["customer"])

    if (not data_store.find_user(email = "prof@study.iitm.ac.in")):
        data_store.create_user(username = "prof", email = "prof@study.iitm.ac.in", password = hash_password("prof@pass"), roles = ["professional"])


    db.session.commit()



