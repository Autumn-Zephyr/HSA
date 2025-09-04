# from multiprocessing.pool import AsyncResult
from flask import current_app as app, jsonify, make_response, render_template, request, send_file, send_from_directory, abort
from flask_security import auth_required, verify_password, hash_password
import datetime
import json
import os
from models import db, USERS, ROLES, PROFESSIONALS, CUSTOMERS, SERVICES, REQUESTS
from werkzeug.utils import secure_filename
import pandas as pd
from celery import shared_task
from celery.contrib.abortable import AbortableTask  
from celery.result import AsyncResult
# from celery.schedules import crontab
# from tasks import db_to_csv


data_store = app.security.datastore


# celery tasks

@shared_task(bind=True, base=AbortableTask, ignore_result=False)
def RequestsCSV(self):
    # Import the app and the db session to make sure the context is available
    from app import app, db  # Adjust the import according to your structure

    with app.app_context():
        req_id = []
        service_name = []
        cust = []
        prof = []
        feedback = []
        rating = []
        request_date = []
        completion_date = []

        try:
            # Query the database
            fetchRequests = db.session.query(
                REQUESTS.request_id,
                REQUESTS.service_name,
                REQUESTS.customer_username,
                REQUESTS.professional_username,
                REQUESTS.feedback,
                REQUESTS.rating,
                REQUESTS.request_date,
                REQUESTS.completion_date
            ).all()

            # Process the fetched requests
            for req in fetchRequests:
                req_id.append(int(req[0]))
                service_name.append(req[1])
                cust.append(req[2])
                prof.append(req[3])
                feedback.append(req[4])
                rating.append(req[5])
                request_date.append(req[6])
                completion_date.append(req[7])

            data = {
                "request_id": req_id,
                "service_name": service_name,
                "customer_username": cust,
                "professional_username": prof,
                "feedback": feedback,
                "rating": rating,
                "request_date": request_date,
                "completion_date": completion_date
            }

            download_dir = os.path.join(os.getcwd(), "downloaded_files")
            if not os.path.exists(download_dir):
                os.makedirs(download_dir)

            requestData = pd.DataFrame(data)
            fileName = "User_Requests.csv"
            filePath = os.path.join(download_dir, fileName)
            requestData.to_csv(filePath, index=False)
            print(f"File saved at: {filePath}")

            return filePath
        except Exception as e:
            print(f"Error occurred: {str(e)}")
            return None


@app.route("/get-csv/requests")
def start_add():
    result = RequestsCSV.delay()
    return {"result_id": result.id}


@app.route("/task-result/<id>")
def task_result(id):
    result = AsyncResult(id)
    print("result", result)
    print("ready", result.ready(), "\n successful", result.successful(), "\n result", result.result)
    return {
        "ready": result.ready(),
        "successful": result.successful(),
        # "value": result.result if result.ready() else "downloaded_files/User_Requests.csv",
        "value": result.result if result.ready() else None,
    }
@app.route("/download/<path:file_path>", methods=['GET'])
def download_file(file_path):
    return send_file(file_path, as_attachment=True)




# api routes

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template('index.html') 
    
    data = request.get_json()
    # role = data.get("role")
    username = data.get("username")
    password = data.get("password")
 
    if not username or not password:
        return jsonify({"message": "Invalid Inputs."}), 404

    user = data_store.find_user(username=username)
    if not user:
        return jsonify({"message": "Invalid Username."}), 404
    
    if verify_password(password, user.password):
        return jsonify({"token": user.get_auth_token(), "email": user.email, "role": user.roles[0].name})

    return jsonify({"message": "Wrong Password."}), 400

@app.route('/register/', methods=["GET", "POST"])
def register():
    # data = request.get_json()  
    # print("Received Data:", data)
    # role = data.get("role") 
    # email = data.get("email")
    # full_name = data.get("full_name")
    # username = data.get("username")
    # password = data.get("password")
    # address = data.get("address")
    # pincode = data.get("pincode")

    role = request.form.get("role") if request.form else request.json.get("role")
    email = request.form.get("email") if request.form else request.json.get("email")
    full_name = request.form.get("full_name") if request.form else request.json.get("full_name")
    username = request.form.get("username") if request.form else request.json.get("username")
    password = request.form.get("password") if request.form else request.json.get("password")
    address = request.form.get("address") if request.form else request.json.get("address")
    pincode = request.form.get("pincode") if request.form else request.json.get("pincode")
    


    # url=""
    
    # if 'file' in request.files:
    #     file = request.files['file']
    #     if file and file.filename:
    #         file_name = secure_filename(file.filename)
    #         url = f'./frontend/public/professional_cv/{username}_{file_name}'
    #         file.save(f".{url}")


    if not email or not password or role not in ["admin", "professional", "customer"]:
        return jsonify({"message": "Invalid Inputs!"}), 404
    
    user = data_store.find_user(email=email)
    if user:
        return jsonify({"message": "User already exists."}), 404
    
    user = data_store.find_user(username=username)
    if user:
        return jsonify({"message": "Username is taken."}), 404

    try:
        data_store.create_user(username=username, email=email, password=password, roles=[role], active=True)

        if role == "professional":
            # experience = data.get("experience")
            # service_name = data.get("service_name")
            experience = request.form.get("experience") if request.form else request.json.get("experience")
            service_name = request.form.get("service_name") if request.form else request.json.get("service_name")
                
            new_professional = PROFESSIONALS(username = username, full_name = full_name, service_name = service_name, experience = experience, address = address, pincode = pincode, resume = "", email = email)
            db.session.add(new_professional)

        elif role == "customer":
            new_customer = CUSTOMERS(username = username, full_name = full_name, address = address, pincode = pincode, email = email)
            db.session.add(new_customer)
        db.session.commit()
        return jsonify({"message": "User Created!"}), 200
    except:
        db.session.rollback()
        return jsonify({"message": "Error! Unable to create user."}), 400

@app.get("/protected/")
@auth_required()
def protected():
    return "<h1>You are an authenticated user.</h1>"


@app.get('/cache')
def cache():
    return jsonify({"message": "Cache cleared."}), 200


### --- Admin Routes --- ###


# check

@app.route("/admin/", methods=["GET", "POST"])
@auth_required()
def admin():
    if request.method == "GET":
        return render_template('admin.html')


@app.route("/admin/add_service/", methods=["POST"])
def add_service():
    
    data = request.get_json()
    service_name = data.get("service_name")
    description = data.get("description")
    base_price = data.get("base_price")
    time_required = data.get("time_required")

    new_service = SERVICES(service_name = service_name, description = description, base_price = base_price, time_required = time_required)
    db.session.add(new_service)
    db.session.commit()

    return jsonify({"message": "New Service Created!"}), 200

# check

@app.route("/verify_professional/<string:username>/")
def verify_professional(username):

    data = PROFESSIONALS.query.filter_by(username=username).first()
    data.accepted = True
    db.session.commit()
    return jsonify({"message": "Professional Accepted."}), 200


@app.route("/flagging/<string:username>/")
def flagging(username):
    
    user = PROFESSIONALS.query.filter_by(username=username).first()
    if user:
        user.flag = not user.flag
        db.session.commit()
        return jsonify({"message": "Professional flag status updated."}), 200

    user = CUSTOMERS.query.filter_by(username=username).first()
    if user:
        user.flag = not user.flag
        db.session.commit()
        return jsonify({"message": "Customer flag status updated."}), 200

    return jsonify({"message": "User not found."}), 404

@app.route("/admin/professionals/")
@app.cache.cached(timeout=60)
def get_professionals():
    professionals = PROFESSIONALS.query.filter_by(accepted=True).all()
    response = []
    for prof in professionals:
        # Calculate average rating
        avg_rating = None
        if prof.total_services > 0:
            avg_rating = round(prof.total_rating / prof.total_services, 1)
            
        response.append({
            "username": prof.username,
            "full_name": prof.full_name,
            "service_name": prof.service_name,
            "experience": prof.experience,
            "rating": avg_rating,
            "flag": prof.flag,
            "total_services": prof.total_services
        })
    return jsonify(response), 200

@app.route("/admin/customers/")
@app.cache.cached(timeout=60)
def get_customers():
    customers = CUSTOMERS.query.all()
    response = []
    for customer in customers:
        # Get total requests for each customer
        total_requests = REQUESTS.query.filter_by(customer_username=customer.username).count()
        
        response.append({
            "username": customer.username,
            "full_name": customer.full_name,
            "address": customer.address,
            "pincode": customer.pincode,
            "flag": customer.flag,
            "total_requests": total_requests
        })
    return jsonify(response), 200

@app.route("/delete_service/<string:service_name>/")
def delete_service(service_name):
    
    service = SERVICES.query.filter_by(service_name=service_name).first()
    db.session.delete(service)
    db.session.commit()

    return jsonify({"message": "Service Deleted!"}), 200


@app.route("/update_service/<string:service_name>/", methods=["POST"])
def update_service(service_name):    

    data = request.get_json()
    service = SERVICES.query.filter_by(service_name=service_name).first()
    service.description = data.get("description")
    service.base_price = data.get("base_price")
    service.time_required = data.get("time_required")
    db.session.commit()

    return jsonify({"message": "Service Updated!"}), 200


@app.route("/admin/services/")
@app.cache.cached(timeout=60)
def admin_services():
    data = SERVICES.query.all()
    response = []
    for i in data:
        response.append({"service_id": i.service_id, "service_name": i.service_name, "description": i.description, "base_price": i.base_price, "time_required": i.time_required})
    return response, 200


@app.route("/admin/professional_requests/")
def professional_requests():    
    data = PROFESSIONALS.query.filter_by(accepted=False).all()
    response = []
    for i in data:
        response.append({"username": i.username, "full_name": i.full_name, "service_name": i.service_name, "experience": i.experience, "address": i.address, "pincode": i.pincode, "accepted": i.accepted, "flag": i.flag, "resume": i.resume})
    return response, 200


@app.route("/admin/professional-details/<string:username>/")
def get_professional_details(username):
    professional = PROFESSIONALS.query.filter_by(username=username).first()
    
    if not professional:
        return jsonify({"message": "Professional not found"}), 404
        
    response = {
        "username": professional.username,
        "full_name": professional.full_name,
        # "email": professional.email,
        "service_name": professional.service_name,
        "experience": professional.experience,
        "address": professional.address,
        "pincode": professional.pincode,
        "resume": professional.resume,
        "accepted": professional.accepted,
        "flag": professional.flag
    }
    
    return jsonify(response), 200

@app.route("/admin/statistics/")
def admin_statistics():
    
    professional_count = PROFESSIONALS.query.filter_by(accepted=True).count()
    customer_count = CUSTOMERS.query.count()
    
    # Get request counts
    all_requests = REQUESTS.query.all()
    ongoing_requests = sum(1 for r in all_requests if r.acceptance == "Accepted" and not r.work_status)
    completed_requests = sum(1 for r in all_requests if r.work_status)
    pending_requests = sum(1 for r in all_requests if r.acceptance == "Pending")
    rejected_requests = sum(1 for r in all_requests if r.acceptance == "Rejected")
    
    return jsonify({
        "professional_count": professional_count,
        "customer_count": customer_count,
        "ongoing_requests": ongoing_requests,
        "completed_requests": completed_requests,
        "pending_requests": pending_requests,
        "rejected_requests": int(rejected_requests)
    }), 200



# @app.route("/admin/download_report/", methods=["GET"])
# def download_report():
#     # Get data from database - completed requests

#     task = db_to_csv.delay()  # .delay() starts the task asynchronously
#     # result = task.get(timeout=10)

#     data = REQUESTS.query.filter_by(acceptance='Completed').all()
    
#     # Prepare CSV data
#     csv_data = []
#     # Add headers
#     headers = ["Request ID", "Service", "Customer", "Professional", "Rating", "Feedback", 
#                "Request Date", "Completion Date"]
#     csv_data.append(headers)
    
#     # Add rows
#     for req in data:
#         row = [
#             req.request_id,
#             req.service_name,
#             req.customer_username,
#             req.professional_username,
#             req.rating,
#             req.feedback,
#             req.request_date.strftime('%Y-%m-%d') if req.request_date else '',
#             req.completion_date.strftime('%Y-%m-%d') if req.completion_date else ''
#         ]
#         csv_data.append(row)
    
#     # Create CSV string
#     import csv
#     import io
#     si = io.StringIO()
#     writer = csv.writer(si)
#     writer.writerows(csv_data)
    
#     # Create the response
#     output = make_response(si.getvalue())
#     output.headers["Content-Disposition"] = "attachment; filename=service_report.csv"
#     output.headers["Content-type"] = "application/json"
    
#     return output



# @app.route("/admin/download_report/", methods=["GET"])
# def download_report():
#     try:
#         # Start async task and wait for result
#         task = db_to_csv.delay()
#         result = task.get(timeout=10)  # Wait up to 10 seconds for result
        
#         if not result:
#             return jsonify({"error": "Failed to generate CSV"}), 500
            
#         # Create the response with CSV data
#         output = make_response(result)
#         output.headers["Content-Disposition"] = "attachment; filename=service_report.csv"
#         output.headers["Content-type"] = "text/csv"  # Changed from application/json
        
#         return output
        
#     except Exception as e:
#         print(f"Error in download_report: {str(e)}")
#         return jsonify({"error": "Failed to generate report"}), 500





### --- Professional Routes --- ###

@app.route("/professional/<string:username>/", methods=["GET", "POST"])
def professional(username):

    if request.method == "GET":
        return render_template('professional.html') 
    
    data = request.get_json()


@app.route("/professional/edit_profile/<string:username>/", methods=["POST"])
def prof_edit_profile(username):

    data = request.get_json()
    user = PROFESSIONALS.query.filter_by(username=username).first()
    user.full_name = data.get("full_name")
    user.experience = data.get("experience")
    user.address = data.get("address")
    user.pincode = data.get("pincode")
    db.session.commit() 

    return jsonify({"message": "Profile Updated!"}), 200


@app.route("/professional/<string:username>/profile/")
def professional_profile(username):

    data = PROFESSIONALS.query.filter_by(username=username).first()
    response = {
        "full_name": data.full_name,
        "address": data.address,
        "experience": data.experience,
        "pincode": data.pincode
    }
    return response, 200


@app.route("/professional/request_acceptance/<int:request_id>/<string:status>/", methods=["PUT"])
def request_acceptance(request_id, status):

    request = REQUESTS.query.filter_by(request_id=request_id).first()
    request.acceptance = status
    db.session.commit()

    return jsonify({"message": "Request Accepted!"}), 200


@app.route("/professional/requests/<string:username>/")
def requests(username):

    data = REQUESTS.query.filter_by(professional_username=username).all()
    
    response = []
    for i in data:
        response.append({"request_id": i.request_id, "service_name": i.service_name, "customer_username": i.customer_username, "request_date": i.request_date, "acceptance": i.acceptance, "work_status": i.work_status, "payment_status": i.payment_status, "rating": i.rating, "feedback": i.feedback, "completion_date": i.completion_date})
    return response, 200


@app.route("/professional/work_status/<int:request_id>/", methods=["PUT"])
def work_status(request_id):

    request = REQUESTS.query.filter_by(request_id=request_id).first()
    request.work_status = True
    request.completion_date = datetime.date.today()
    db.session.commit()
    # print(request.completed_date)

    return jsonify({"message": "Work Status Updated!"}), 200



### --- Customer Routes --- ###


@app.route("/customer/<string:username>/", methods=["GET", "POST"])
def customer(username):

    if request.method == "GET":
        return render_template('customer.html')


@app.route("/customer/edit_profile/<string:username>/", methods=["POST"])
def cust_edit_profile(username):

    data = request.get_json()
    user = CUSTOMERS.query.filter_by(username=username).first()
    user.full_name = data.get("full_name")
    user.address = data.get("address")
    user.pincode = data.get("pincode")
    db.session.commit()

    return jsonify({"message": "Profile Updated!"}), 200

@app.route("/customer/<string:username>/profile/")
def customer_profile(username):

    data = CUSTOMERS.query.filter_by(username=username).first()
    response = {
        "full_name": data.full_name,
        "address": data.address,
        "pincode": data.pincode
    }
    return response, 200


@app.route("/customer/request_service/<int:service_id>/", methods=["POST"])
def request_service(service_id):

    if request.method == "GET":
        return render_template('customer.html')


@app.route("/customer/submit_request/", methods=["POST"])
def submit_request():
    
    data = request.get_json()
    service_name = data.get("service_name")
    customer_username = data.get("customer_username")
    professional_username = data.get("professional_username")
    print(data)
    print(data.get("request_date"))
    request_date = datetime.datetime.strptime(data.get("request_date"), '%Y-%m-%d').date()
    # print(request_date)

    new_request = REQUESTS(service_name = service_name, customer_username = customer_username, professional_username = professional_username, request_date = request_date, acceptance = 'Pending', work_status = False, payment_status = False)
    db.session.add(new_request)
    db.session.commit()

    return jsonify({"message": "Request Created!"}), 200


@app.route("/customer/professionals/<string:service_name>/")
def get_service_professionals(service_name):
    professionals = PROFESSIONALS.query.filter_by(service_name=service_name, accepted=True, flag=False).all()
    
    response = []
    for prof in professionals:
        avg_rating = None
        if prof.total_services > 0:
            avg_rating = round(prof.total_rating / prof.total_services, 1)
            
        response.append({
            "username": prof.username,
            "full_name": prof.full_name,
            "experience": prof.experience,
            "address": prof.address,
            "pincode": prof.pincode,
            "rating": avg_rating,
            "total_services": prof.total_services
        })
    
    return jsonify(response), 200


@app.route("/customer/get_request/<int:request_id>/")
def get_request(request_id):    

    data = REQUESTS.query.filter_by(request_id=request_id).first()
    response = {
        "professional_username": data.professional_username,
        "request_date": data.request_date
    }
    return response, 200


@app.route("/customer/edit_request/<int:request_id>/", methods=["PUT"])
def edit_request(request_id):
    data = request.get_json()
    req = REQUESTS.query.filter_by(request_id=request_id).first()
    req.request_date = datetime.datetime.strptime(data.get("request_date"), 
    '%Y-%m-%d').date()
    db.session.commit()

    return jsonify({"message": "Request Updated!"}), 200


@app.route("/customer/delete_request/<int:request_id>/", methods=["DELETE"])
def delete_request(request_id):
    req = REQUESTS.query.filter_by(request_id=request_id).first()
    db.session.delete(req)
    db.session.commit()

    return jsonify({"message": "Request Deleted!"}), 200

@app.route("/customer/payment_status/<int:request_id>/", methods=["PUT"])
def payment_status(request_id):

    data = request.get_json()
    req = REQUESTS.query.filter_by(request_id=request_id).first()
    req.payment_status = True
    req.acceptance = 'Completed'
    req.feedback = data.get("feedback")
    req.rating = data.get("rating")

    professional = PROFESSIONALS.query.filter_by(username=req.professional_username).first()
    professional.total_services += 1
    professional.total_rating += req.rating

    db.session.commit()

    return jsonify({"message": "Payment Status Updated!"}), 200


@app.route("/customer/services/")
@app.cache.cached(timeout=60)
def customer_services():
    data = SERVICES.query.all()
    response = []
    for i in data:
        response.append({"service_id": i.service_id, "service_name": i.service_name, "description": i.description, "base_price": i.base_price, "time_required": i.time_required})
    return response, 200


@app.route("/customer/requests/<string:username>/")
def customer_requests(username):
    data = REQUESTS.query.all()
    response = []
    for i in data:
        if i.customer_username == username:
            response.append({"request_id": i.request_id, "service_name": i.service_name, "professional_username": i.professional_username, "request_date": i.request_date, "acceptance": i.acceptance, "work_status": i.work_status, "payment_status": i.payment_status, "rating": i.rating, "feedback": i.feedback, "completion_date": i.completion_date})
    return response, 200
# check


@app.route("/customer/statistics/<string:username>/")
def customer_statistics(username):
    # try:
        # Get all requests for this customer
    requests = REQUESTS.query.filter_by(customer_username=username).all()
    
    # Count different request statuses
    pending_requests = sum(1 for r in requests if r.acceptance == "Pending")
    accepted_requests = sum(1 for r in requests if r.acceptance == "Accepted" and not r.work_status)
    completed_requests = sum(1 for r in requests if r.work_status and r.payment_status)
    rejected_requests = sum(1 for r in requests if r.acceptance == "Rejected")
    
    # Calculate average rating given
    ratings = [r.rating for r in requests if r.rating is not None]
    avg_rating = round(sum(ratings) / len(ratings), 1) if ratings else 0
    
    return jsonify({
        "request_counts": {
            "pending": pending_requests,
            "accepted": accepted_requests,
            "completed": completed_requests,
            "rejected": rejected_requests,
            "total": len(requests)
        },
        "average_rating_given": avg_rating
    }), 200
        


