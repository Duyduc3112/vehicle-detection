import os
import cv2
import numpy as np
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from ultralytics import YOLO
from PIL import Image
import io
import base64
from threading import Thread
import time

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'avi', 'mov'}
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create uploads folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load YOLO model
try:
    model_path = '../new model/Real-Time-Vehicle-Detection-and-Traffic-Flow-Classification-System--main/models/best.pt'
    if not os.path.exists(model_path):
        model_path = '../vehicle_classification/runs/detect/vehicle_detection/weights/best.pt'
    if not os.path.exists(model_path):
        model_path = 'yolov8s.pt'  # Fallback to default
    
    model = YOLO(model_path)
    print(f"✓ Model loaded: {model_path}")
except Exception as e:
    print(f"⚠ Error loading model: {e}")
    model = YOLO('yolov8s.pt')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def process_image(image_path):
    """Process image with YOLO detection"""
    img = cv2.imread(image_path)
    if img is None:
        return None, "Error reading image"
    
    results = model(img, conf=0.5, verbose=False)
    annotated_img = results[0].plot()
    
    return annotated_img, None

def process_video(video_path):
    """Process video with YOLO detection"""
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None, "Error opening video"
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    # Output video path
    output_path = os.path.join(UPLOAD_FOLDER, f"output_{int(time.time())}.mp4")
    
    # Define codec
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Run detection every frame
        results = model(frame, conf=0.5, verbose=False)
        annotated_frame = results[0].plot()
        
        out.write(annotated_frame)
        frame_count += 1
        
        if frame_count % 30 == 0:
            print(f"Processed {frame_count} frames...")
    
    cap.release()
    out.release()
    
    return output_path, None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file format. Allowed: ' + ', '.join(ALLOWED_EXTENSIONS)}), 400
        
        filename = secure_filename(file.filename)
        timestamp = int(time.time())
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        file.save(filepath)
        
        # Determine file type
        file_ext = filename.rsplit('.', 1)[1].lower()
        
        if file_ext in {'mp4', 'avi', 'mov'}:
            # Process video
            output_path, error = process_video(filepath)
            if error:
                return jsonify({'error': error}), 500
            return jsonify({
                'success': True,
                'type': 'video',
                'output_file': os.path.basename(output_path),
                'message': 'Video processed successfully'
            })
        else:
            # Process image
            result_img, error = process_image(filepath)
            if error:
                return jsonify({'error': error}), 500
            
            # Convert to base64 for display
            _, buffer = cv2.imencode('.jpg', result_img)
            img_base64 = base64.b64encode(buffer).decode()
            
            return jsonify({
                'success': True,
                'type': 'image',
                'image': f'data:image/jpeg;base64,{img_base64}',
                'message': 'Image processed successfully'
            })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download processed video"""
    try:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        return send_file(filepath, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/webcam')
def webcam():
    return render_template('webcam.html')

@app.route('/api/webcam-stream')
def webcam_stream():
    """Stream frames from webcam"""
    def generate():
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Resize frame for faster processing
                frame = cv2.resize(frame, (640, 480))
                
                # Run detection
                results = model(frame, conf=0.5, verbose=False)
                annotated_frame = results[0].plot()
                
                # Encode frame to JPEG
                _, buffer = cv2.imencode('.jpg', annotated_frame)
                frame_bytes = buffer.tobytes()
                
                # Yield frame in multipart format
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n'
                       b'Content-Length: ' + str(len(frame_bytes)).encode() + b'\r\n\r\n'
                       + frame_bytes + b'\r\n')
                
                # Control frame rate
                time.sleep(0.03)  # ~30 FPS
        finally:
            cap.release()
    
    return app.response_class(
        generate(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': 'File too large. Max size: 100MB'}), 413

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'model': str(model)})

if __name__ == '__main__':
    print("=" * 50)
    print("🚗 Vehicle Detection Web App")
    print("=" * 50)
    print(f"📁 Uploads folder: {os.path.abspath(UPLOAD_FOLDER)}")
    print(f"🤖 Model: {model}")
    print("=" * 50)
    print("\n🌐 Starting server at http://localhost:5000")
    print("Press CTRL+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
