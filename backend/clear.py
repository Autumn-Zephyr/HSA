from app import celery_app

def clear_tasks():
    cleared = celery_app.control.purge()
    print(f"Cleared {cleared} tasks from the queue.")

if __name__ == "__main__":
    clear_tasks()