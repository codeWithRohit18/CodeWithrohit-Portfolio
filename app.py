from flask import Flask, render_template

app=Flask(__name__)

# Route For Main Page
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/eduction')
def eduction():
    return render_template('eduction.html')

if __name__=='__main__':
    app.run(debug=True,port=400)