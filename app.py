from flask import Flask, request, jsonify
from flask_cors import CORS
import process_sanskrit as ps
import re

app = Flask(__name__)
CORS(app)

def clean_definitions(content):
    """
    Recursively flattens the dictionary data into a simple list of strings.
    Strips HTML tags and removes extra whitespace.
    """
    results = []
    
    if isinstance(content, str):
        # Strip HTML tags like <s>, <i>, <div n="1"> etc.
        clean = re.sub(r'<[^>]*>', '', content)
        # Normalize whitespace
        clean = re.sub(r'\s+', ' ', clean).strip()
        if clean:
            results.append(clean)
            
    elif isinstance(content, list):
        for item in content:
            results.extend(clean_definitions(item))
            
    elif isinstance(content, dict):
        for value in content.values():
            results.extend(clean_definitions(value))
            
    return results

@app.route('/split')
def split_word():
    word = request.args.get('word')
    if not word: return jsonify({"error": "No word"}), 400
    try:
        split_result = ps.split(word)
        if split_result and isinstance(split_result[0], list):
            components = split_result[0]
        else:
            components = split_result if split_result else [word]
        
        components = [c for c in components if c]
        is_compound = len(components) > 1
        return jsonify({"is_compound": is_compound, "components": components})
    except Exception as e:
        return jsonify({"is_compound": False, "components": [word]})

@app.route('/meaning')
def get_meaning():
    word = request.args.get('word')
    try:
        raw_results = ps.process(word, 'mw', 'ap90', 'cae', 'bhs')
        if not raw_results:
            return jsonify([])

        final_output = []
        for entry in raw_results:
            # Flatten the dictionary entry into a source -> list of strings map
            dict_data = entry[6]
            formatted_defs = {}
            
            for source, content in dict_data.items():
                cleaned = clean_definitions(content)
                if cleaned:
                    formatted_defs[source] = cleaned

            final_output.append({
                "stem": entry[0],
                "type": entry[1] if entry[1] else "morphology",
                "detected_tags": entry[2] if entry[2] else [["form recognized"]],
                "definitions": formatted_defs
            })
        return jsonify(final_output)
    except Exception as e:
        print(f"Meaning error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)