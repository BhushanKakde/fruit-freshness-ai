# Fruit Freshness AI 🍎🥦

**Fruit Freshness AI** is a web application that detects the type of fruit or vegetable from an image and predicts its freshness percentage using AI and computer vision.

---

## Features

- Upload an image of a fruit or vegetable.
- Detect the type of fruit/vegetable.
- Predict the freshness percentage.
- Supports real-time capture using webcam.
- Built with **Python (FastAPI)** for backend and **React + TailwindCSS** for frontend.
- Uses a trained **TensorFlow/Keras** model for prediction.

---

## Project Structure
fruit-freshness-ai/
│
├── backend/ # FastAPI backend
│ ├── app.py # Main API routes
│ ├── utils/
│ │ └── predict.py # Model prediction utilities
│ ├── model/ # Trained model & labels
│ ├── venv/ # Python virtual environment (ignored in git)
│ └── data/ # Dataset folder (ignored in git)
│
├── frontend/ # React frontend
│ ├── src/
│ │ ├── components/
│ │ │ ├── UploadImage.jsx
│ │ │ ├── WebcamCapture.jsx
│ │ │ └── ResultDisplay.jsx
│ │ ├── App.jsx
│ │ └── main.jsx
│ ├── index.html
│ ├── package.json
│ └── .gitignore
│
├── .gitignore
└── README.md


---

## Installation

### Backend

1. Navigate to the backend folder:  
```bash
cd backend


Create and activate a virtual environment:

python -m venv venv
# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Run the backend server:

uvicorn app:app --reload --host 127.0.0.1 --port 8000

Frontend

Navigate to the frontend folder:

cd frontend


Install dependencies:

npm install


Run the React app:

npm run dev


Open the browser at http://localhost:5173 (or the port shown in the terminal).

Usage

Upload an image of a fruit or vegetable.

Click Upload & Predict.

The app will display:

Detected fruit/vegetable name

Freshness percentage

Model Training

The model is a CNN (Convolutional Neural Network) built with TensorFlow/Keras.

Training script: backend/train_model.py

Input images are resized to 100x100.

Supports data augmentation: rotation, shift, zoom, horizontal flip.

Trained model is saved as backend/model/fruit_model.h5.

Class labels are saved in backend/model/labels.json.

Notes

Large files like model weights, dataset, and virtual environments are ignored in GitHub using .gitignore.

Ensure the backend is running before using the frontend app.

Supported formats: .jpg, .jpeg, .png.

Tech Stack

Backend: FastAPI, Python, TensorFlow/Keras, Pillow

Frontend: React, TailwindCSS, Axios

Deployment: Localhost (future deployment possible with Docker/Vercel/Heroku)
