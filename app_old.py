from flask import Flask, request, jsonify
from flask_cors import CORS
import process_sanskrit as ps

app = Flask(__name__)
CORS(app) # This allows your website to talk to this backend

@app.route('/meaning')
def get_meaning():
    # 1. Get the word from the URL (e.g., /meaning?word=yoga)
    word = request.args.get('word')
    
    if not word:
        return jsonify({"error": "No word provided"}), 400

    # 2. Use the library to process the Sanskrit word
    try:
        result = ps.process(word, 'ap90', 'cae', 'gra', 'bhs', "mw", {"infinitives": True, "max_compounds": 10})
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Sanskrit Backend is running on http://127.0.0.1:5000")
    app.run(debug=True)