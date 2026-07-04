# Lightweight FastAPI File Sharing Backend & Frontend

A lightweight, cloud-deployable file-sharing application built with **FastAPI** and **Tailwind CSS**. Designed for effortless deployment on platforms like **Render** or **Vercel**.

## 📁 Repository Structure

```text
.
├── main.py              # FastAPI application & endpoints (/upload, /files/{filename})
├── requirements.txt     # Python dependencies
├── Procfile             # Render / Heroku process file
├── render.yaml          # Render Blueprint declaration
├── vercel.json          # Vercel Serverless Function configuration
├── static/
│   └── index.html       # Single HTML frontend with Tailwind CSS & Drag-and-Drop
└── README.md            # Documentation
```

---

## ⚡ Features

1. **`POST /upload`**: Accepts files via `UploadFile`, saves them to a container-friendly upload directory (`uploads/` or `/tmp/uploads`), and returns a clean, direct access URL.
2. **`GET /files/{filename}`**: Serves raw file bytes directly with proper MIME headers.
3. **CORS Enabled**: Configured with standard `CORSMiddleware` (`allow_origins=["*"]`) allowing external frontend applications or AI agents to perform direct HTTP `GET` requests.
4. **Minimalist UI**: Modern drag-and-drop web frontend with live link output and a 1-click "Copy Link" button.

---

## 🚀 Local Development

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Local Server**:
   ```bash
   uvicorn main.py:app --reload --port 8000
   ```

3. **Access App**:
   Open `http://localhost:8000` in your browser.

---

## 🌐 Cloud Deployment Instructions

### Option 1: Deploy to Render (Recommended)

1. Push this repository to **GitHub**.
2. Go to [Render Dashboard](https://dashboard.render.com/) and click **New > Web Service**.
3. Connect your GitHub repository.
4. Set the following settings:
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Click **Create Web Service**.

Alternatively, Render will automatically detect the `render.yaml` blueprint.

---

### Option 2: Deploy to Vercel

1. Install the Vercel CLI or connect your repository on [Vercel](https://vercel.com).
2. Deploy directly with:
   ```bash
   vercel --prod
   ```
3. Vercel uses `vercel.json` to handle routes via `@vercel/python`. Note: For persistent storage on Vercel, use `/tmp` or external cloud storage (e.g., AWS S3).
