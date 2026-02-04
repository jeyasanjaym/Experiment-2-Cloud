from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        roll = request.form.get("roll")
        dept = request.form.get("dept")

        return f"""
        <h2>Registration Successful</h2> 
        <p><b>Name:</b> {name}</p>
        <p><b>Roll No:</b> {roll}</p>
        <p><b>Department:</b> {dept}</p>
        """

    return """
    <h2>Student Registration Form</h2>
    <form method="post">
        Name: <input type="text" name="name" required><br><br>
        Roll No: <input type="text" name="roll" required><br><br>
        Department: <input type="text" name="dept" required><br><br>
        <input type="submit" value="Register">
    </form>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
