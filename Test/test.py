from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Store data in memory (for demo purposes)
data_list = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name")
    age = request.form.get("age")
    if name and age:
        new_entry = {"name": name, "age": age}
        data_list.append(new_entry)
        return jsonify(new_entry)  # return new row as JSON
    return jsonify({"error": "Missing data"}), 400

@app.route("/data")
def data():
    return jsonify(data_list)  # return full data if needed

if __name__ == "__main__":
    app.run(debug=True)
