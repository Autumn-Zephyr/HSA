
from flask import Flask
from flask_cors import CORS
from config import LocalDevelopmentConfig
from models import db, USERS, ROLES
from flask_security import Security, SQLAlchemyUserDatastore 
from resources import api
from flask_caching import Cache
from celery_config import celery_init_app
from celery.result import AsyncResult
from celery import shared_task
from celery.contrib.abortable import AbortableTask
from celery.schedules import crontab
import flask_excel as excel
import redis


def createApp():
    app = Flask(__name__, template_folder='templates')
    CORS(app)
    app.config.from_object(LocalDevelopmentConfig)

    # model initialisation
    db.init_app(app)
    cacher = Cache(app)
    excel.init_excel(app)
    api.init_app(app)

    # flask security
    data_store = SQLAlchemyUserDatastore(db, USERS, ROLES)

    app.cache = cacher
    app.security = Security(app, datastore=data_store, register_blueprint=False)
    app.app_context().push()

    return app

app = createApp()



app.config["CELERY"] = {
    "broker_url": "redis://localhost:6379/0",
    "result_backend": "redis://localhost:6379/0",
    "task_track_started": True,
    "task_ignore_result": False,
    "result_extended": True,
    "beat_schedule": {
        "run-every-day-at-6pm": {
            "task": "schedule.send_email_reminder",
            "schedule": crontab(hour=18, minute=00),
        },
        "run-on-first-of-every-month": {
            "task": "schedule.monthly_report_generator",
            "schedule": crontab(hour=10, minute=00, day_of_month='1'),
        },
    },
}
celery_app = celery_init_app(app)
import routes

if __name__ == "__main__":
    app.run(debug=True)
