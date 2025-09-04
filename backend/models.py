from flask_sqlalchemy import SQLAlchemy
from flask_security import UserMixin, RoleMixin
from datetime import datetime



db = SQLAlchemy()

class USERS(db.Model, UserMixin):

    __tablename__ = "user_details"
    username = db.Column(db.String, primary_key = True)
    email = db.Column(db.String, unique = True, nullable = False)
    password = db.Column(db.String, nullable = False)

    # flask-security specific
    fs_uniquifier = db.Column(db.String, unique = True, nullable = False)
    active = db.Column(db.Boolean, default = True)
    roles = db.relationship("ROLES", backref = "bearers", secondary = "users_roles")


class ROLES(db.Model, RoleMixin):

    __tablename__ = "role_details"
    name = db.Column(db.String, primary_key = True)
    # role = db.Relationship("Role", backref = "bearers", secondary = "user_roles")


class USERS_ROLES(db.Model):

    __tablename__ = "users_roles"
    id = db.Column(db.Integer, autoincrement = True, primary_key = True)
    role_name = db.Column(db.String, db.ForeignKey("role_details.name"))
    user_name = db.Column(db.String, db.ForeignKey("user_details.username"))


class PROFESSIONALS(db.Model):

    __tablename__ = "professionals"
    profesional_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    username = db.Column(db.String, unique = True, nullable = False)
    full_name = db.Column(db.String, nullable = False)
    email = db.Column(db.String, nullable = True)
    service_name = db.Column(db.String, nullable = False)
    experience = db.Column(db.Integer, nullable = False)
    total_rating = db.Column(db.Integer, default = 0)
    total_services = db.Column(db.Integer, default = 0)
    address = db.Column(db.String, nullable = False)
    pincode = db.Column(db.Integer, nullable = False)
    resume = db.Column(db.String, nullable = True)
    accepted = db.Column(db.Boolean, default = False)
    flag = db.Column(db.Boolean, default = False)
    requests = db.relationship("REQUESTS", backref = "professionals", cascade = "delete,all")


class CUSTOMERS(db.Model):

    __tablename__ = "customers"
    customer_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    username = db.Column(db.String, unique = True, nullable = False)
    full_name = db.Column(db.String, nullable = False)
    email = db.Column(db.String, nullable = True)
    pincode = db.Column(db.Integer, nullable = False)
    address = db.Column(db.String, nullable = False)
    flag = db.Column(db.Boolean, default = False)
    requests = db.relationship("REQUESTS", backref = "customers", cascade = "delete,all")


class SERVICES(db.Model):

    __tablename__ = "services"
    service_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    service_name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.String, nullable = False)
    base_price = db.Column(db.Integer, nullable = False)
    time_required = db.Column(db.String, nullable = False)
    requests = db.relationship("REQUESTS", backref = "services", cascade = "delete,all")


class REQUESTS(db.Model):

    __tablename__ = "requests"
    request_id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    service_name = db.Column(db.String, db.ForeignKey("services.service_name"))
    customer_username = db.Column(db.String, db.ForeignKey("customers.username"))
    professional_username = db.Column(db.String, db.ForeignKey("professionals.username"))
    acceptance = db.Column(db.String, default = "Pending")
    work_status = db.Column(db.Boolean, default = False)
    payment_status = db.Column(db.Boolean, default = False)
    rating = db.Column(db.Integer, default = 0)
    feedback = db.Column(db.String)
    request_date = db.Column(db.DateTime)
    completion_date = db.Column(db.DateTime)



