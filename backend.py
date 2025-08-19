import os
import json
from flask import Flask, jsonify, send_from_directory
from google.cloud import bigquery
from google.oauth2 import service_account

app = Flask(__name__, static_folder='.')

# Load service account key
try:
    # Ensure the path is correct relative to where backend.py is run
    # If backend.py is in the root, and service-account-key.json is in the root
    # then 'service-account-key.json' is correct.
    # If backend.py is in a subfolder, adjust path accordingly.
    service_account_path = 'service-account-key.json'
    credentials = service_account.Credentials.from_service_account_file(service_account_path)
    client = bigquery.Client(credentials=credentials, project=credentials.project_id)
except Exception as e:
    print(f"Error loading service account key or initializing BigQuery client: {e}")
    client = None # Set client to None to handle errors gracefully

@app.route('/')
def index():
    return send_from_directory('html', 'index.html')

@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory('css', filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    return send_from_directory('js', filename)

@app.route('/api/images')
def get_images():
    if client is None:
        return jsonify({"error": "BigQuery client not initialized. Check service account key."}), 500

    query = """
        SELECT
            gs_uri
        FROM
            `johanesa-playground-326616.putra_poc.event_images`
        LIMIT 100
    """
    
    try:
        query_job = client.query(query)
        rows = query_job.result()
        
        images = []
        for row in rows:
            # Convert gs_uri to a publicly accessible HTTP URL
            # gs://bucket-name/path/to/image.jpg -> https://storage.googleapis.com/bucket-name/path/to/image.jpg
            gcs_uri = row.gs_uri
            if gcs_uri.startswith("gs://"):
                public_url = gcs_uri.replace("gs://", "https://storage.googleapis.com/")
                images.append({"gcs_uri": public_url})
            else:
                # If it's not a gs:// URI, append as is (or handle error/log)
                images.append({"gcs_uri": gcs_uri})
        
        return jsonify(images)
    except Exception as e:
        print(f"Error querying BigQuery: {e}")
        return jsonify({"error": "Failed to fetch images from BigQuery."}), 500

if __name__ == '__main__':
    # For local development, you might want to run this with debug=True
    # In production, use a production-ready WSGI server like Gunicorn
    app.run(debug=True, host='0.0.0.0', port=5000)