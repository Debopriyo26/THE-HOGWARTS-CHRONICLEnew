from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'lumos_maxima_secret_key'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit-admission', methods=['POST'])
def submit_admission():
    if request.method == 'POST':
        student_name = request.form.get('full_name')
        preferred_house = request.form.get('house_preference')
        flash(f"⚡ Congratulations {student_name}! Your application has reached Hogwarts. House: {preferred_house}.")
        return redirect(url_for('home'))

@app.route('/contact-ministry', methods=['POST'])
def contact_ministry():
    if request.method == 'POST':
        sender_name = request.form.get('name')
        flash(f"📬 Owl dispatched! The Ministry has received a message from {sender_name}.")
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)