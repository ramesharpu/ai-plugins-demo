from flask import Flask, request

app = Flask(__name__)

def greet(name):
    """Greet a person by name"""
    return f"Hello, {name}! Welcome to Flask."

@app.route('/')
def home():
    """Home route"""
    return "Welcome to the Flask App!"

@app.route('/greet/<name>')
def greet_route(name):
    """Route to greet a user"""
    return greet(name)

@app.route('/greet', methods=['GET', 'POST'])
def greet_form():
    """Route with form support"""
    if request.method == 'POST':
        name = request.form.get('name', 'Guest')
        return greet(name)
    return '''
    <form method="post">
        <input type="text" name="name" placeholder="Enter your name">
        <button type="submit">Greet Me</button>
    </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)