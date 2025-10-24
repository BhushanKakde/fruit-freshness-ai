import tensorflow as tf
import numpy as np
from PIL import Image
import io, os, json

MODEL_PATH = os.path.join("model", "fruit_model.h5")
LABELS_PATH = os.path.join("model", "labels.json")
IMG_SIZE = (100, 100)

# Load labels and model lazily
_labels = None
_model = None

def load_model_and_labels():
    global _model, _labels
    if _labels is None:
        if os.path.exists(LABELS_PATH):
            with open(LABELS_PATH, "r", encoding="utf-8") as f:
                _labels = json.load(f)
            # labels.json may be dict {class_name:idx} or list; normalize to list index->name
            if isinstance(_labels, dict):
                # convert to list where index->name
                inv = {v: k for k, v in _labels.items()}
                maxidx = max(inv.keys())
                labels_list = [inv[i] for i in range(maxidx+1)]
                _labels = labels_list
        else:
            _labels = None
    if _model is None:
        if os.path.exists(MODEL_PATH):
            _model = tf.keras.models.load_model(MODEL_PATH)
        else:
            _model = None
    return _model, _labels

def _preprocess_pil(img: Image.Image):
    img = img.convert("RGB").resize(IMG_SIZE)
    arr = np.array(img).astype("float32") / 255.0
    arr = np.expand_dims(arr, 0)
    return arr

def predict_from_path(path: str):
    model, labels = load_model_and_labels()
    if model is None or labels is None:
        return {"error": "Model or labels not found. Train the model first."}
    img = Image.open(path)
    x = _preprocess_pil(img)
    preds = model.predict(x)
    idx = int(np.argmax(preds[0]))
    conf = float(preds[0][idx])
    name = labels[idx] if idx < len(labels) else str(idx)
    return {"fruit": name, "confidence": round(conf, 4)}

def predict_from_bytes(b: bytes):
    model, labels = load_model_and_labels()
    if model is None or labels is None:
        return {"error": "Model or labels not found. Train the model first."}
    img = Image.open(io.BytesIO(b))
    x = _preprocess_pil(img)
    preds = model.predict(x)
    idx = int(np.argmax(preds[0]))
    conf = float(preds[0][idx])
    name = labels[idx] if idx < len(labels) else str(idx)
    return {"fruit": name, "confidence": round(conf, 4)}
