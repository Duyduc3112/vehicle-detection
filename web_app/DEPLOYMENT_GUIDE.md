# 🚗 Vehicle Detection Web App - Deployment Guide

## 📋 Local Setup

```bash
cd web_app
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
python app.py
```

Open browser: **http://localhost:5000**

---

## 🌐 Deploy to Cloud

### Option 1: **Render** (Easiest - Free)

1. Go to https://render.com
2. Sign up with GitHub
3. Create new "Web Service"
4. Connect your GitHub repo
5. Fill in:
   - **Name**: vehicle-detection
   - **Build command**: `pip install -r web_app/requirements.txt`
   - **Start command**: `cd web_app && gunicorn app:app`
6. Click Deploy

⚠️ **Note**: Add `gunicorn==21.2.0` to requirements.txt:

```bash
pip install gunicorn
pip freeze > web_app/requirements.txt
```

---

### Option 2: **Heroku** (Popular but paid now)

1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli
2. Go to web_app folder
3. Create Procfile:

```
web: gunicorn app:app --timeout 120
```

4. Deploy:

```bash
heroku login
heroku create vehicle-detection
git push heroku main
heroku open
```

---

### Option 3: **Railway** (Simple - Free tier)

1. Go to https://railway.app
2. Sign up with GitHub
3. Create new project
4. Connect GitHub repo
5. Select `web_app` folder
6. Set start command: `gunicorn app:app`
7. Deploy

---

### Option 4: **PythonAnywhere** (Best for Python)

1. Go to https://www.pythonanywhere.com
2. Sign up (free tier available)
3. Upload files via Web UI
4. Create web app with Flask
5. Point to `web_app/app.py`
6. Configure WSGI file

---

### Option 5: **Docker + AWS/Google Cloud**

Create `Dockerfile` in web_app folder:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"]
```

Build and deploy:

```bash
docker build -t vehicle-detection .
docker run -p 5000:5000 vehicle-detection
```

---

## 🔧 Important for Production

### 1. Update `app.py` for production:

```python
if __name__ == '__main__':
    app.run(
        debug=False,  # Change to False
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000))
    )
```

### 2. Optimize for deployment:

- Reduce model size or use quantized version
- Set upload size limit: Already done (100MB)
- Add timeouts for video processing
- Use background jobs for video processing

```python
pip install celery redis  # For async tasks
```

### 3. Add error handling:

Already implemented in `app.py` with try-catch blocks

### 4. Security considerations:

```python
# Add to app.py
from flask_cors import CORS
from flask_limiter import Limiter

CORS(app)  # Allow cross-origin requests
limiter = Limiter(app, key_func=...)  # Rate limiting
```

---

## 📊 Performance Tips

1. **Reduce model size**:
```python
model = YOLO('yolov8n.pt')  # Nano model (faster)
```

2. **Enable GPU** (if available):
```python
results = model(frame, device=0)  # GPU:0
```

3. **Batch processing**:
```python
results = model(images_batch)  # Process multiple frames
```

4. **Cache results**:
```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})
```

---

## ✅ Testing Deployment

```bash
# Test locally first
python app.py

# Test with production settings
gunicorn app:app -w 4

# Check performance
curl http://localhost:5000/health
```

---

## 🔗 Your App URLs

- **Local**: http://localhost:5000
- **Render**: https://vehicle-detection.onrender.com
- **Railway**: https://vehicle-detection-production.up.railway.app
- **PythonAnywhere**: https://yourusername.pythonanywhere.com

---

## 📱 Troubleshooting

### Port already in use
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux
lsof -i :5000
kill -9 <PID>
```

### Out of memory
- Use smaller model: `yolov8n.pt`
- Reduce upload size limit
- Process videos in chunks

### Model download fails
- Download model manually: `yolov8s.pt`
- Add to repository before deploying

### Webcam not working in deployed version
- Webcam only works in local environment
- Disable webcam feature for production or use IP camera streams

---

## 🚀 Quick Deploy Command

```bash
# For Render
echo "web: cd web_app && gunicorn app:app --timeout 120" > Procfile

# For Heroku
heroku create vehicle-detection
git push heroku main

# For Railway  
railway link
railway up
```

---

## 📞 Support

If you have issues, check:
1. All dependencies installed: `pip list`
2. Model files exist and accessible
3. Sufficient disk space for uploads
4. Required permissions for camera/upload folder

---

**Built with ❤️ using YOLOv8**
