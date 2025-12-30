from app import app


@app.route('/')
def index():
    return "Hello Flask!"


@app.route('/a')
def indexa():
    return "Hello Flask a!"
