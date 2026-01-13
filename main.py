from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__, template_folder='.')

# SECURITY WARNING: Change this to a random string in production
app.secret_key = 'super_secret_key_for_session_management'

# Valid users dictionary
USERS = {
    "luka gurgenidze": "goa667",
    "luka lanchava": "goa667",
    "giorgi varadashvili": "goa667"
}

@app.route('/')
def home():
    # If already logged in, go straight to dashboard
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username in USERS and USERS[username] == password:
            # Create session
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
            
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    # Protect this route: Check if user is logged in
    if 'username' not in session:
        return redirect(url_for('login'))
    
    return render_template('index.html', user=session['username'], is_admin=True)

@app.route('/statistics')
def statistics():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('statistics.html')

@app.route('/settings')
def settings():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('settings.html')

@app.route('/profile')
def profile():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('profile.html')

@app.route('/schedule')
def schedule():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('schedule.html')

@app.route('/reports')
def reports():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('reports.html')

@app.route('/notifications')
def notifications():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('notifications.html')

@app.route('/help')
def help_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('help.html')

@app.route('/students_db')
def students_db():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('students_db.html')

@app.route('/aura_summary')
def aura_summary():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('aura_summary.html')

@app.route('/student_evaluation.html')
def student_evaluation():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('student_evaluation.html')

@app.route('/activity_log')
def activity_log():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('activity_log.html')

@app.route('/student_login')
def student_login():
    return render_template('student_login.html')

@app.route('/student_dashboard')
def student_dashboard():
    return render_template('student_dashboard.html')

@app.route('/student_homework')
def student_homework():
    return render_template('student_homework.html')

@app.route('/student_resources')
def student_resources():
    return render_template('student_resources.html')

@app.route('/student_schedule')
def student_schedule():
    return render_template('student_schedule.html')

@app.route('/student_news')
def student_news():
    return render_template('student_news.html')

@app.route('/student_contact')
def student_contact():
    return render_template('student_contact.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
