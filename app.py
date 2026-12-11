
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def register():

    errors = {}
    success = ""

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")

        # Validate name
        if not name:
            errors["name"] = "Name cannot be empty."

        # Validate email
        if not email or "@" not in email or "." not in email.split("@")[-1]:
            errors["email"] = "Please enter a valid email address."

        # Validate phone number
        if not phone.isdigit() or len(phone) != 10:
            errors["phone"] = "Phone number must contain exactly 10 digits."

        # Validate password
        if len(password) < 8:
            errors["password"] = "Password must contain at least 8 characters."

        # Check validation results
        if not errors:
            success = "Student registration successful!"

    return render_template(
        "register.html",
        errors=errors,
        success=success
    )


if __name__ == "__main__":
    app.run(debug=True)
