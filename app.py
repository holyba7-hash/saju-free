from flask import Flask, render_template, request
from pdf_generator import generate_pdf
from email_sender import send_email

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    name = request.form['name']
    birthdate = request.form['birthdate']
    gender = request.form['gender']
    topic = request.form['topic']
    email = request.form.get('email')

    analysis = f"""<h3>{name}님의 사주 간단 분석</h3>
    <p>생년월일: {birthdate}</p>
    <p>성별: {gender}</p>
    <p>상담 분야: {topic}</p>
    <p>※ 심층 분석은 상담 시 진행됩니다.</p>"""

    pdf_path = generate_pdf(name, analysis)

    if email:
        send_email(email, pdf_path)

    return render_template('result.html', analysis=analysis, pdf_path=pdf_path)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
