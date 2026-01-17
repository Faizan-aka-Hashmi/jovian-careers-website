from flask import Flask

# Create an instance of the Flask class and assign it to the variable 'app'.
# The first argument, __name__, is a special Python variable that holds the name
# of the current module (e.g., "__main__" if run directly).
# Flask uses this argument to determine the root path of the application
# so it can locate related resources like the "templates" and "static" folders.
app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hello Hashmi"


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
