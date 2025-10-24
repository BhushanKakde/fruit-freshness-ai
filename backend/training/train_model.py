import os, json, argparse
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, GlobalAveragePooling2D
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

# Arguments
parser = argparse.ArgumentParser()
parser.add_argument("--data_dir", type=str, default="./data", help="path containing train/ validation/ test")
parser.add_argument("--out", type=str, default="./model/fruit_model.h5", help="model output path")
parser.add_argument("--epochs", type=int, default=20)
parser.add_argument("--batch_size", type=int, default=16)
args = parser.parse_args()

train_dir = os.path.join(args.data_dir, "train")
val_dir = os.path.join(args.data_dir, "validation")

if not os.path.isdir(train_dir) or not os.path.isdir(val_dir):
    raise SystemExit(f"Train or validation directory not found. Expected {train_dir} and {val_dir}")

# Image size & batch
IMG_SIZE = (100, 100)
BATCH = args.batch_size

# Data generators
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=30,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

train_gen = train_datagen.flow_from_directory(
    train_dir, target_size=IMG_SIZE, batch_size=BATCH, class_mode='categorical'
)
val_gen = val_datagen.flow_from_directory(
    val_dir, target_size=IMG_SIZE, batch_size=BATCH, class_mode='categorical'
)

num_classes = train_gen.num_classes
print("Classes:", train_gen.class_indices)

# Build model using MobileNetV2
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(*IMG_SIZE,3))
base_model.trainable = False  # Freeze base initially

model = Sequential([
    base_model,
    GlobalAveragePooling2D(),
    Dense(256, activation='relu'),
    Dropout(0.4),
    Dense(num_classes, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.summary()

# Callbacks
os.makedirs(os.path.dirname(args.out), exist_ok=True)
callbacks = [
    EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
    ModelCheckpoint(args.out, monitor='val_accuracy', save_best_only=True)
]

# Train
model.fit(train_gen, validation_data=val_gen, epochs=args.epochs, callbacks=callbacks)

# Save labels mapping index->name
labels = [None] * num_classes
for k, v in train_gen.class_indices.items():
    labels[v] = k
labels_path = os.path.join(os.path.dirname(args.out), "labels.json")
with open(labels_path, "w", encoding="utf-8") as f:
    json.dump(labels, f, ensure_ascii=False, indent=2)

print("Saved model to", args.out)
print("Saved labels to", labels_path)
