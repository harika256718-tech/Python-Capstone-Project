from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Expense Tracker</h1>
    <h2>Welcome to My Expense Tracker!</h2>
    <p>My Python Capstone Project</p>
    <ul>
        <li>Add Expenses</li>
        <li>View Expenses</li>
        <li>Update Expenses</li>
        <li>Delete Expenses</li>
    </ul>
    """

if __name__ == "__main__":
    app.run()
