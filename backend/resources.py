from flask import jsonify
from flask_restful import Api, Resource, fields, marshal_with, request
from flask_security import auth_required, current_user
from models import db, REQUESTS
import datetime

api = Api(prefix="/api")

request_fields = {
    "request_id": fields.Integer,
    "service_name": fields.String,
    "customer_username": fields.String,
    "professional_username": fields.String,
    "acceptance": fields.Boolean,
    "work_status": fields.Boolean,
    "payment_status": fields.Boolean,
    "rating": fields.Integer,
    "feedback": fields.String,
    "request_date": fields.DateTime,
    "completion_date": fields.DateTime
}


class Request_API(Resource):

    @marshal_with(request_fields)
    @auth_required("token")
    def get(self, request_id):

        request = REQUESTS.query.get(request_id)

        if not request:
            return {"message": "Not Found!"}, 404
        return request


    @auth_required("token")
    def delete(self, request_id):

        request = REQUESTS.query.get(request_id)

        if not request:
            return {"message": "Not Found!"}, 404

        if request.customer_id == current_user.customer_id:
            db.session.delete(request)
            db.session.commit()
        else:
            return {"message": "Not the Valid customer."}, 403 


class Request_List_API(Resource):

    @marshal_with(request_fields)
    @auth_required("token")
    def get(self):

        requests = REQUESTS.query.all()
        return requests
    
    def post(self):
        data = request.get_json()
        service_name = data.get("service_name")
        professional_username = data.get("professional_username")
        request_date = datetime.date.today()
        
        req = REQUESTS(service_name = service_name, customer_username = current_user.username, professional_username = professional_username, request_date = request_date, acceptance = False, work_status = False, payment_status = False)
        db.session.add(req)
        db.session.commit()
        
        return jsonify({"message": "Request Placed."})


api.add_resource(Request_API, "/request/<int:request_id>")
api.add_resource(Request_List_API, "/requests")
