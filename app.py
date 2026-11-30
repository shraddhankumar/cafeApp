from flask import flask


@app.route('/')
def home():
    return "welcome to cafe app"
@app.route('alerts')
def alerts():
    return "notification"

@app.route('login')
def login():
    return "login sucessfull"
    if__name__=="_main_":
        app.run(debug=True)