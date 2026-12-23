# 🌿 PlantDoc AI — AI-Based Plant Disease Detection

An intelligent web application that detects plant diseases from leaf images using
**MobileNetV2** deep learning, built with **Flask**, **TensorFlow/Keras**, and **SQLite**.

---

## 📋 Project Structure

```
Plantdisease/
├── app.py                  # Flask web application (main entry point)
├── train_model.py          # Model training script (MobileNetV2)
├── database.py             # SQLite prediction history helper
├── disease_info.py         # Disease descriptions & recommendations
├── requirements.txt        # Python dependencies
│
├── model/                  # Trained model files (generated after training)
│   ├── plant_disease_model.h5
│   └── class_names.txt
│
├── static/
│   ├── css/style.css       # Custom stylesheet
│   ├── js/                 # JavaScript (optional extras)
│   └── uploads/            # Uploaded leaf images
│
└── templates/
    ├── base.html           # Shared layout
    ├── index.html          # Home / upload page
    ├── result.html         # Prediction result page
    ├── history.html        # Prediction history page
    └── 404.html            # Error page
```

---

## ⚙️ Setup Instructions

### 1. Prerequisites

- Python **3.9 – 3.11** (TensorFlow 2.13 does not support Python 3.12+)
- pip (comes with Python)

### 2. Create a virtual environment (recommended)

```powershell
# In the project folder
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

> **Note:** TensorFlow installation can take a few minutes.
> If you have a GPU, install `tensorflow-gpu` instead of `tensorflow`.

---

## 🧠 Training the Model

### Step 1 — Get the dataset

Download the **PlantVillage** dataset from Kaggle:
👉 https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset

Extract it so the structure looks like:

```
Plantdisease/
└── dataset/
    ├── Apple___Apple_scab/
    │   ├── image1.jpg
    │   └── ...
    ├── Apple___healthy/
    ├── Tomato___Late_blight/
    └── ...   (38 class folders total)
```

### Step 2 — Run training

```powershell
python train_model.py --data_dir dataset --epochs 10 --batch_size 32
```

| Argument | Default | Description |
|---|---|---|
| `--data_dir` | `dataset` | Path to your dataset folder |
| `--epochs` | `10` | Phase-1 transfer learning epochs |
| `--batch_size` | `32` | Batch size (reduce to 16 if low RAM) |
| `--fine_tune_epochs` | `5` | Phase-2 fine-tuning epochs |

Training saves two files:
- `model/plant_disease_model.h5` — the trained model
- `model/class_names.txt` — ordered list of class names

---

## 🚀 Running the Web Application

```powershell
python app.py
```

Then open your browser at: **http://localhost:5000**

---

## 🌐 Application Features

| Feature | Description |
|---|---|
| **Upload & Predict** | Drag-and-drop or click to upload a leaf image (PNG/JPG/WEBP) |
| **38 Disease Classes** | Covers 14 crops including Tomato, Potato, Apple, Corn, Grape, and more |
| **Confidence Score** | Visual progress bar showing model certainty |
| **Disease Info** | Description, prevention tips, and treatment recommendations |
| **Prediction History** | SQLite-backed history with thumbnails and delete options |
| **REST API** | `POST /api/predict` endpoint for programmatic access |

---

## 🔌 REST API

**Endpoint:** `POST /api/predict`

```powershell
# Example using curl
curl -X POST http://localhost:5000/api/predict \
     -F "file=@leaf.jpg"
```

**Response:**
```json
{
  "class_name": "Tomato___Late_blight",
  "display_name": "Tomato – Late Blight",
  "plant": "Tomato",
  "confidence": 94.72,
  "description": "Late blight (Phytophthora infestans) ...",
  "prevention": ["Apply systemic fungicides ...", "..."],
  "is_healthy": false,
  "image_url": "http://localhost:5000/static/uploads/abc123.jpg"
}
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---|---|
| `Model not found` warning on startup | Run `python train_model.py` first |
| `pip install` fails for TensorFlow | Ensure Python 3.9–3.11; try `pip install tensorflow==2.13.0` |
| Low confidence scores | Use clear, well-lit photos; ensure the leaf fills most of the frame |
| `OOM` / out-of-memory during training | Reduce `--batch_size` to 16 or 8 |
| Port 5000 already in use | Change port in `app.py`: `app.run(port=5001)` |

---

## 📚 Technologies Used

| Component | Technology |
|---|---|
| Deep Learning Model | MobileNetV2 (TensorFlow/Keras) |
| Web Framework | Flask 2.3 |
| Database | SQLite (via Python `sqlite3`) |
| Image Processing | Pillow |
| Frontend | Bootstrap 5, Bootstrap Icons |
| Dataset | PlantVillage (38 classes, 14 crops) |

---

## 🔮 Future Improvements

- Real-time camera detection via webcam
- Multi-language support (regional languages)
- Weather-based disease risk prediction
- AI-powered agricultural chatbot
- Mobile app (React Native / Flutter)

---

## ⚠️ Disclaimer

This application is intended for **educational and research purposes only**.
Always consult a qualified agricultural expert or extension officer for
professional plant disease diagnosis and treatment decisions.
