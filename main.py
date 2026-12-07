from flask import Flask

app = Flask (__name__)

@app.route("/")
def home():
    return "Hello, Examination Portal!"

@app.route("/about")
def about():
    return "This portal manages exams, slots and bookings."

@app.route("/exam/<int:exam_id>")
def show_exam(exam_id):
    return f"You are viewing exam number {exam_id}"

@app.route("/hello/<name>")
def hello(name):
    return f"Hello, {name}!"

@app.route("/exam/<int:exam_id>/slot/<int:slot_id>")
def show_slot(exam_id, slot_id):
    return f"Exam {exam_id}, Slot {slot_id}"

@app.route("/fuck/off/<name1>")
def fuck_off(name1):
    return f"Fuck Off {name1}"

if __name__ == "__main__":
    app.run(debug=True)