import ast
import json
import shutil
from pathlib import Path

from django.conf import settings


def parse_filter(text):
    # "{'title': 'shopping'}" -> {'title': 'shopping'}
    return ast.literal_eval(text)


def load_notes_file(uploaded_file):
    # a list of {"title": ..., "body": ...}
    return json.loads(uploaded_file.read())


def backup_db(name):
    target = settings.BASE_DIR / "backups" / Path(name).name
    shutil.copy(settings.BASE_DIR / "db.sqlite3", target)
