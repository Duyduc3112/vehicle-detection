# 🚗 Vehicle Detection Web App

A real-time vehicle detection system powered by **YOLOv8** with web interface supporting:
- ✅ Image detection (JPG, PNG, GIF)
- ✅ Video processing (MP4, AVI, MOV)
- ✅ Real-time webcam streaming
- ✅ Interactive web UI
- ✅ Cloud deployment ready

## 🚀 Quick Start

### Local Development

```bash
# 1. Navigate to folder
cd web_app

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run app
python app.py

# 5. Open browser
# Visit: http://localhost:5000
```

## 📱 Features

### Upload Section
- **Drag & drop** ảnh/video
- **Real-time detection** with bounding boxes
- **Download processed videos**
- Support files up to 100MB

### Webcam Section
- **Live streaming** from webcam
- **Real-time detection** with YOLOv8
- **Smooth 30 FPS** performance

### Web Interface
- Modern, responsive design
- Easy-to-use file upload
- Real-time status updates
- Beautiful dark theme

## 🌐 Deployment

### 1️⃣ **Render** (Recommended for Beginners)
Easiest cloud deployment, free tier available.

```bash
# 1. Go to https://render.com
# 2. Connect GitHub
# 3. Create Web Service
# 4. Select "web_app" folder
# 5. Build: pip install -r requirements.txt
# 6. Start: gunicorn app:app
# 7. Click Deploy
```

**Your app will be at**: `https://vehicle-detection-xxx.onrender.com`

---

### 2️⃣ **Railway**
Simple and fast deployment.

```bash
# 1. Go to https://railway.app
# 2. Connect GitHub
# 3. Select project and deploy
# 4. Set PORT env variable if needed
```

---

### 3️⃣ **Heroku** (Popular option)
```bash
# Install Heroku CLI
pip install heroku

# Login
heroku login

# Create app
heroku create vehicle-detection-yourname

# Add Procfile (already included)
# Deploy
git push heroku main

# Open
heroku open
```

---

### 4️⃣ **Docker Deployment**
For AWS, Google Cloud, or DigitalOcean.

```bash
# Build
docker build -t vehicle-detection .

# Run locally
docker run -p 5000:5000 vehicle-detection

# Push to Docker Hub and deploy
docker tag vehicle-detection username/vehicle-detection
docker push username/vehicle-detection
```

---

### 5️⃣ **PythonAnywhere**
Best for Python web apps.

```bash
# 1. Sign up at https://www.pythonanywhere.com
# 2. Upload files
# 3. Create web app with Flask
# 4. Point to web_app/app.py
# 5. Reload
```

---

## 📊 File Structure

```
web_app/
├── app.py                    # Main Flask application
├── requirements.txt          # Dependencies
├── Procfile                  # For Heroku/Railway
├── templates/
│   ├── index.html           # Main UI
│   └── webcam.html          # Webcam page
├── static/                  # CSS/JS (future)
├── uploads/                 # Temporary file storage
└── DEPLOYMENT_GUIDE.md      # Detailed guide
```

## ⚙️ Configuration

### Environment Variables (for production)
```bash
# .env file or environment
FLASK_ENV=production
MODEL_PATH=models/best.pt
UPLOAD_MAX_MB=100
DEBUG=False
```

### Model Settings (in app.py)
```python
# Change confidence threshold
results = model(frame, conf=0.5)  # 0.0-1.0

# Use different model size
model = YOLO('yolov8n.pt')  # Nano (fastest)
model = YOLO('yolov8s.pt')  # Small
model = YOLO('yolov8m.pt')  # Medium (default)
```

## 🔧 Troubleshooting

### App won't start
```bash
# Check Python version (need 3.8+)
python --version

# Check virtual environment
pip list

# Check Flask installation
python -c "import flask; print(flask.__version__)"
```

### Port already in use
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :5000
kill -9 <PID>
```

### Model not loading
```bash
# Download model manually
from ultralytics import YOLO
model = YOLO('yolov8s.pt')

# Or copy model file to:
web_app/models/best.pt
```

### Webcam not working
- Check browser permissions (allow camera)
- For deployed version, webcam only works on HTTPS
- Use IP camera streams instead

### Video processing timeout
- Reduce video resolution
- Use smaller model (yolov8n)
- Increase timeout in production

---

## 🚀 Performance Tips

1. **Use GPU** (if available):
```python
results = model(frame, device=0)  # GPU
```

2. **Reduce input size**:
```python
results = model(frame, imgsz=416)  # Smaller = faster
```

3. **Lower confidence**:
```python
results = model(frame, conf=0.3)  # More detections
```

4. **Batch processing** (multiple images):
```python
results = model(images_batch)
```

---

## 📈 Monitoring & Logging

Check server health:
```bash
curl http://your-app.com/health
```

View logs:
- **Local**: Terminal output
- **Render**: Dashboard → Logs
- **Railway**: Deployments → Logs
- **Heroku**: `heroku logs --tail`

---

## 🔒 Security Notes

1. **File Upload Validation** ✓ (implemented)
2. **File Size Limits** ✓ (100MB max)
3. **Temporary File Cleanup** (can be added)
4. **Rate Limiting** (for production, use flask-limiter)
5. **CORS Protection** (configured)

---

## 📞 FAQ

**Q: Can I use this on mobile?**  
A: Yes! The interface is responsive. Webcam works on mobile too (with permissions).

**Q: How long to process a video?**  
A: Depends on video length. ~30 FPS with YOLOv8s model.

**Q: Can I use custom trained model?**  
A: Yes! Replace model path in app.py line 25.

**Q: Maximum file size?**  
A: Currently 100MB (configurable in app.py line 15).

**Q: Does it work offline?**  
A: Yes! Works completely offline after deployment.

**Q: Can I add more features?**  
A: Easily! The app is modular and extensible.

---

## 🛠️ Future Enhancements

- [ ] Database to store detection history
- [ ] Analytics dashboard
- [ ] Multiple model support
- [ ] Custom alert triggers
- [ ] API endpoints for automation
- [ ] Email notifications
- [ ] Export reports (CSV, PDF)
- [ ] Multi-user support with authentication

---

## 📄 License

This project uses YOLOv8 (AGPL License)

---

## 🎉 Next Steps

1. ✅ Run locally to test
2. 📦 Create GitHub repository
3. 🚀 Deploy to Render/Railway (5 minutes)
4. 📱 Share link with others
5. 📊 Monitor and optimize

---

**Built with ❤️ using YOLOv8 | Easy to deploy, powerful detection**

For detailed deployment guide, see [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
