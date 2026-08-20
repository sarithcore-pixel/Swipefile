from flask import Flask, request, jsonify
from googleplayscraper import app
import time

app_flask = Flask(__name__)

@app_flask.route('/scrape', methods=['POST'])
def scrape_app():
    data = request.json
    package_name = data.get('package_name')
    
    if not package_name:
        return jsonify({"error": "No package name provided"}), 400
        
    try:
        result = app(package_name)
        return jsonify({
            "title": result['title'],
            "rating": result['score'],
            "reviews": result['ratings'],
            "installs": result['installs']
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app_flask.run(host='0.0.0.0', port=8080)