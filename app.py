from flask import Flask,render_template,request,jsonify
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    data = request.get_json()
    text = data['text']
    language = data['language']
    # Add translation logic here (e.g., call an external API or use a library)
    response = requests.get('https://api.mymemory.translated.net/get', params={
        'q': text,
        'langpair': f'en|{language}'
    })
    result = response.json()
    return jsonify({'translation': result['responseData']['translatedText']})
 

if __name__ == '__main__':
    app.run(debug=True)