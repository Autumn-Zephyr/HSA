

from celery import Celery, Task
from flask import Flask

def celery_init_app(app: Flask) -> Celery:
    celery_app = Celery(app.name, broker='redis://localhost:6379/0', backend='redis://localhost:6379/0')
    celery_app.conf.update(app.config.get("CELERY", {}))
    celery_app.set_default()
    app.extensions["celery"] = celery_app
    return celery_app


