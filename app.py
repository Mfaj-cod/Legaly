from flask import Flask, render_template, request, jsonify
from module.get_ans import generate_answer

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('chat.html')

@app.route('/ask', methods=['POST'])
def ask():
    query = request.json.get('query', '')
    answer = generate_answer(query)
    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(debug=True)
