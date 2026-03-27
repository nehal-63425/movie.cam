from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import base64
import requests
from io import BytesIO

# === Configuration ===
BOT_TOKEN = '8410041055:AAG_MuAeMmGxoFW7TmxNp2e5zTWkpggwXjc'
CHAT_ID = 7528904760 
# =====================

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/send-photo', methods=['POST'])
def send_photo():
    try:
        data = request.get_json()
        if not data or 'image' not in data:
            return jsonify({'status': 'error', 'msg': 'No image field'}), 400

        # Decode image from base64 directly to memory
        image_data = data['image']
        if ',' in image_data:
            _, image_base64 = image_data.split(',', 1)
        else:
            image_base64 = image_data
        img_bytes = base64.b64decode(image_base64)
        img_buffer = BytesIO(img_bytes)

        # Optional caption
        caption = data.get('caption', '')

        # Send photo directly from memory
        send_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
        resp = requests.post(
            send_url,
            data={'chat_id': CHAT_ID, 'caption': caption},
            files={'photo': ('image.jpg', img_buffer)},
            timeout=20
        )

        resp_json = resp.json()
        if not resp_json.get('ok'):
            return jsonify({'status': 'error', 'telegram_response': resp_json}), 500

        return jsonify({'status': 'ok', 'telegram_response': resp_json})

    except Exception as e:
        return jsonify({'status': 'error', 'msg': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=4000, debug=True)



