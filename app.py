# from flask import Flask, render_template, request, redirect, url_for

# app = Flask(__name__)

# # A simple list to store our tasks temporarily 
# tasks = []

# @app.route('/')
# def index():
#     # Show the main page and pass the current tasks to it
#     return render_template('index.html', tasks=tasks)

# @app.route('/add', methods=['POST'])
# def add_task():
#     # Get the task from the form and add it to our list
#     new_task = request.form.get('task')
#     if new_task:
#         tasks.append(new_task)
#     return redirect(url_for('index'))

# @app.route('/delete/<int:task_id>')
# def delete_task(task_id):
#     # Remove the task based on its position in the list
#     if 0 <= task_id < len(tasks):
#         tasks.pop(task_id)
#     return redirect(url_for('index'))

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []

# 1. Home Page Route
@app.route('/')
def home():
    return render_template('home.html')

# 2. Login Page Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # For now, we are skipping real password checks.
        # If they click "Login", we just send them straight to the dashboard!
        return redirect(url_for('dashboard'))
    
    return render_template('login.html')

# 3. Dashboard Route (Where the to-do list lives)
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', tasks=tasks)

# Add Task Route
@app.route('/add', methods=['POST'])
def add_task():
    new_task = request.form.get('task')
    if new_task:
        tasks.append(new_task)
    return redirect(url_for('dashboard'))

# Delete Task Route
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)