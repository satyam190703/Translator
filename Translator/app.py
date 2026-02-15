from flask import Flask, render_template, request, jsonify
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

# Route to render the page
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle AJAX translation
@app.route('/translate', methods=['POST'])
def translate():
    data = request.get_json()
    source_text = data.get('source_text', '')
    dest_lang = data.get('language', 'en')
    try:
        translated = translator.translate(source_text, dest=dest_lang)
        return jsonify({'translated_text': translated.text})
    except Exception as e:
        return jsonify({'translated_text': f"Error: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True)
