---
name: django-security-review
description: Review a Django project for the security holes this course fixed. Use when the user asks for a security review of a Django app.
argument-hint: <path to the Django project>
allowed-tools: Read Grep Glob Bash(uv run bandit *) Bash(uv run pip-audit *)
---

# Django security review

Review the Django project in the folder `$ARGUMENTS`. Change nothing. For each finding, report the file, the line, why it is dangerous and the fix.

## Steps

1. Run `uv run bandit -r $ARGUMENTS -x $ARGUMENTS/.venv,$ARGUMENTS/attacks.py` and keep its findings.
2. Run `uv run pip-audit $ARGUMENTS` and keep the vulnerable packages.
3. Read the code and check every rule below. Bandit reads only Python, so it cannot see templates, who owns a note, or a password saved without hashing.
4. Report the findings, most dangerous first, then the rules that passed.

## Rules

### 1. eval runs input
- Bad: `eval(request.GET["filter"])`
- Good: `ast.literal_eval(request.GET["filter"])`

### 2. pickle runs uploaded data
- Bad: `pickle.loads(upload.read())`
- Good: `json.loads(upload.read())`

### 3. shell=True runs a typed name
- Bad: `subprocess.run(f"cp db.sqlite3 {name}", shell=True)`
- Good: `shutil.copy("db.sqlite3", "backups/" + Path(name).name)`

### 4. A secret key in the code
- Bad: `SECRET_KEY = "django-insecure-abc123"`
- Good: `SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]`, with `.env` listed in `.gitignore`

### 5. A vulnerable package
- Bad: `django==6.1.0`, which pip-audit reports
- Good: `django~=6.1.4`

### 6. Debug and HTTPS settings
- Bad: `DEBUG = True`, and no `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` or `SECURE_SSL_REDIRECT`
- Good: `DEBUG` and `ALLOWED_HOSTS` read from the environment, and the three HTTPS settings set to `True` inside `if not DEBUG:`

### 7. SQL injection
- Bad: `cursor.execute(f"SELECT * FROM notes WHERE title LIKE '%{q}%'")`
- Good: `Note.objects.filter(owner=request.user, title__icontains=q)`

### 8. XSS in a template
- Bad: `{{ note.body|safe }}`
- Good: `{{ note.body|linebreaks }}`

### 9. CSRF on a form
- Bad: `@csrf_exempt` above `note_delete`, and a POST form with no token
- Good: no decorator, and `{% csrf_token %}` inside the form

### 10. Reading someone else's note
- Bad: `Note.objects.get(pk=pk)`
- Good: `get_object_or_404(Note, pk=pk, owner=request.user)`

### 11. Plain-text passwords
- Bad: `User.objects.create(username=name, password=password)`
- Good: `UserCreationForm(request.POST)`, with `AUTH_PASSWORD_VALIDATORS` not empty

## Out of scope

- CSP, the Content-Security-Policy header.
- HSTS, the Strict-Transport-Security header.
- Deployment: servers, hosting and certificates.
- `attacks.py`: the course's attack scripts, unsafe on purpose.
