from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>مرحباً بك في موقعي!</h1><p>هذا الموقع يعمل على السحابة.</p>"

if __name__ == '__main__':
    app.run(debug=True)
