import re
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
import database

app = Flask(__name__)
app.secret_key = "mec_comp20039_secret_key"

MODULES = [
    "Scripting Language Programming (COMP 20039)",
    "Database Management Systems",
    "Software Engineering",
    "Computer Networks"
]

database.init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        student_id = request.form.get("student_id", "").strip().upper()
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        age_str = request.form.get("age", "").strip()
        module = request.form.get("module", "").strip()
        reg_date = request.form.get("reg_date", "").strip()

        errors = []

        if not student_id:
            errors.append("Student ID is required.")
        elif len(student_id) < 4 or len(student_id) > 15 or not student_id.isalnum():
            errors.append("Student ID must be 4-15 alphanumeric characters.")
        elif database.student_id_exists(student_id):
            errors.append(f"Student ID '{student_id}' is already registered.")

        if not full_name:
            errors.append("Full Name is required.")
        elif len(full_name) < 3 or len(full_name) > 80:
            errors.append("Full Name must be between 3 and 80 characters.")

        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not email:
            errors.append("Email address is required.")
        elif not re.match(email_pattern, email):
            errors.append("Please enter a valid email address.")

        age = None
        if not age_str:
            errors.append("Age is required.")
        else:
            try:
                age = int(age_str)
                if age < 16 or age > 65:
                    errors.append("Age must be between 16 and 65.")
            except ValueError:
                errors.append("Age must be a valid whole number.")

        if module not in MODULES:
            errors.append("Please select a valid module from the list.")

        if not reg_date:
            errors.append("Registration Date is required.")
        else:
            try:
                datetime.strptime(reg_date, "%Y-%m-%d")
            except ValueError:
                errors.append("Registration Date must be in YYYY-MM-DD format.")

        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("register.html", modules=MODULES, form_data=request.form)

        database.add_registration(student_id, full_name, email, age, module, reg_date)
        flash("Student registered successfully!", "success")
        return redirect(url_for("register"))

    return render_template("register.html", modules=MODULES, form_data={})

@app.route("/records")
def records():
    rows = database.get_all_registrations()
    return render_template("records.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=True)
