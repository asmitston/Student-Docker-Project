
from flask import Flask, render_template, request

app = Flask(__name__)

students = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("Asmitston")
        roll = request.form.get("007")
        course = request.form.get("cse")

        student = {
            "name": name,
            "roll": roll,
            "course": course
        }

        students.append(student)

    return render_template("index.html", students=students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
