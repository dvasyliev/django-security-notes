import pickle
import subprocess

from django.conf import settings


def parse_filter(text):
    # "{'title': 'shopping'}" -> {'title': 'shopping'}
    return eval(text)


def load_notes_file(uploaded_file):
    # a list of {"title": ..., "body": ...}
    return pickle.loads(uploaded_file.read())


def backup_db(name):
    subprocess.run(f"cp db.sqlite3 backups/{name}", shell=True, cwd=settings.BASE_DIR)
