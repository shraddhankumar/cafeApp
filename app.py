from flask import flask


@app.route('/')
def home():
    return "welcome to cafe app"
    if__name__=="_main_":
        app.run(debug=True)