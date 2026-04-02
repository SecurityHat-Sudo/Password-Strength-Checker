from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_password_strength(password):
    score = 0
    remarks = []

    #1
    if len(password) >= 8:
        score += 1
    else:
        remarks.append("Too short (needs 8+ chars")

    #2
    if re.search(r"\d", password):
        score += 1
    else:
        remarks.append("Missing a number")

    #3
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("Missing an uppercase letter")

    #4
    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        remarks.append("Missing a special character (@, $, !, etc.")

    return score, remarks

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        pwd = request.form.get('password')
        score, feedback = check_password_strength(pwd)

        labels = {0: "Dangerously Weak", 1: "Weak", 2: "Fair", 3: "Good", 4: "Strong"}
        result = {"label": labels[score], "score": score, "feedback": feedback}

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
