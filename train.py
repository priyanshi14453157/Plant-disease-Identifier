"""
Plant Disease Detection - Model Training Script
Dataset: PlantVillage (available on Kaggle)
  https://www.kaggle.com/datasets/emmarex/plantdisease
  Download and extract into ./dataset/ so the structure is:
    dataset/
      PlantVillage/
        PlantVillage/
          Pepper__bell___Bacterial_spot/
          Potato___Early_blight/
          ...
"""

import os
import sys
import json
import random
import argparse
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau

# ── Config ────────────────────────────────────────────────────────────────────
_ap = argparse.ArgumentParser()
_ap.add_argument("--data", default="./dataset/PlantVillage/PlantVillage", help="folder of class sub-folders")
_ap.add_argument("--epochs", type=int, default=20)
_ap.add_argument("--finetune-epochs", type=int, default=10)
_ap.add_argument("--max-per-class", type=int, default=500)
_ap.add_argument("--img-size", type=int, default=224)
_ap.add_argument("--fast", action="store_true", help="quick preset: 160px, 150 imgs/class, 4 epochs, no fine-tuning")
_ap.add_argument("--no-pretrained", action="store_true", help="skip ImageNet weights (offline / testing)")
ARGS = _ap.parse_args()
if ARGS.fast:
    ARGS.img_size, ARGS.max_per_class, ARGS.epochs, ARGS.finetune_epochs = 160, 150, 4, 0

DATASET_DIR      = ARGS.data
MODEL_PATH       = "./model/plant_disease_model.keras"
LABELS_PATH      = "./model/class_labels.json"
IMG_SIZE         = ARGS.img_size
BATCH_SIZE       = 32
EPOCHS           = ARGS.epochs
VALIDATION_SPLIT = 0.2
MAX_PER_CLASS    = ARGS.max_per_class   # cap every class at this many images → perfect balance
SEED             = 42

# ── Collect file paths per class ──────────────────────────────────────────────
print("[INFO] Loading dataset from:", DATASET_DIR)

class_names = sorted([
    d for d in os.listdir(DATASET_DIR)
    if os.path.isdir(os.path.join(DATASET_DIR, d))
])
NUM_CLASSES = len(class_names)
class_to_idx = {name: idx for idx, name in enumerate(class_names)}

print(f"[INFO] Found {NUM_CLASSES} classes: {class_names}")

os.makedirs("./model", exist_ok=True)
idx_to_class = {v: k for k, v in class_to_idx.items()}
with open(LABELS_PATH, "w") as f:
    json.dump(idx_to_class, f)
print(f"[INFO] Class labels saved to {LABELS_PATH}")

# ── Build balanced file list ──────────────────────────────────────────────────
all_paths, all_labels = [], []
random.seed(SEED)

for cls in class_names:
    cls_dir = os.path.join(DATASET_DIR, cls)
    files = [
        os.path.join(cls_dir, fn)
        for fn in os.listdir(cls_dir)
        if fn.lower().endswith((".jpg", ".jpeg", ".png"))
    ]
    random.shuffle(files)
    files = files[:MAX_PER_CLASS]          # cap at MAX_PER_CLASS
    all_paths.extend(files)
    all_labels.extend([class_to_idx[cls]] * len(files))
    print(f"  {cls}: {len(files)} images")

# Shuffle combined list
combined = list(zip(all_paths, all_labels))
random.shuffle(combined)
all_paths, all_labels = zip(*combined)
all_paths  = list(all_paths)
all_labels = list(all_labels)

split = int(len(all_paths) * (1 - VALIDATION_SPLIT))
train_paths,  val_paths  = all_paths[:split],  all_paths[split:]
train_labels, val_labels = all_labels[:split], all_labels[split:]
print(f"[INFO] Train: {len(train_paths)} | Val: {len(val_paths)}")

# ── tf.data pipeline ──────────────────────────────────────────────────────────
def load_and_augment(path, label):
    img = tf.io.read_file(path)
    img = tf.image.decode_image(img, channels=3, expand_animations=False)
    img = tf.image.resize(img, [IMG_SIZE, IMG_SIZE])
    img.set_shape([IMG_SIZE, IMG_SIZE, 3])
    img = img / 255.0
    img = tf.image.random_flip_left_right(img)
    img = tf.image.random_brightness(img, 0.2)
    img = tf.image.random_contrast(img, 0.8, 1.2)
    img = tf.image.random_saturation(img, 0.8, 1.2)
    return img, tf.one_hot(label, NUM_CLASSES)

def load_only(path, label):
    img = tf.io.read_file(path)
    img = tf.image.decode_image(img, channels=3, expand_animations=False)
    img = tf.image.resize(img, [IMG_SIZE, IMG_SIZE])
    img.set_shape([IMG_SIZE, IMG_SIZE, 3])
    img = img / 255.0
    return img, tf.one_hot(label, NUM_CLASSES)

train_ds = (
    tf.data.Dataset.from_tensor_slices((train_paths, train_labels))
    .map(load_and_augment, num_parallel_calls=tf.data.AUTOTUNE)
    .shuffle(1000)
    .batch(BATCH_SIZE)
    .prefetch(tf.data.AUTOTUNE)
)

val_ds = (
    tf.data.Dataset.from_tensor_slices((val_paths, val_labels))
    .map(load_only, num_parallel_calls=tf.data.AUTOTUNE)
    .batch(BATCH_SIZE)
    .prefetch(tf.data.AUTOTUNE)
)

# ── Build Model (MobileNetV2 Transfer Learning) ───────────────────────────────
base_model = MobileNetV2(
    input_shape=(IMG_SIZE, IMG_SIZE, 3),
    include_top=False,
    weights=None if ARGS.no_pretrained else "imagenet",
)
base_model.trainable = False

model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.BatchNormalization(),
    layers.Dense(256, activation="relu"),
    layers.Dropout(0.4),
    layers.Dense(NUM_CLASSES, activation="softmax"),
])

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
    loss="categorical_crossentropy",
    metrics=["accuracy"],
)

model.summary()

# ── Callbacks ─────────────────────────────────────────────────────────────────
callbacks = [
    ModelCheckpoint(MODEL_PATH, save_best_only=True, monitor="val_accuracy", verbose=1),
    EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True, verbose=1),
    ReduceLROnPlateau(monitor="val_loss", factor=0.3, patience=3, verbose=1),
]

# ── Phase 1: Train top layers ─────────────────────────────────────────────────
print("\n[PHASE 1] Training top layers...")
model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS,
    callbacks=callbacks,
)

# ── Phase 2: Fine-tune last 30 layers of base ─────────────────────────────────
print("\n[PHASE 2] Fine-tuning base model...")
if ARGS.finetune_epochs <= 0:
    print("[INFO] Skipping fine-tuning.")
    print(f"\n[DONE] Model saved to {MODEL_PATH}")
    sys.exit(0)
base_model.trainable = True
for layer in base_model.layers[:-30]:
    layer.trainable = False

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
    loss="categorical_crossentropy",
    metrics=["accuracy"],
)

model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=ARGS.finetune_epochs,
    callbacks=callbacks,
)

print(f"\n[DONE] Model saved to {MODEL_PATH}")
