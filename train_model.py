"""
train_model.py
--------------
Trains a MobileNetV2-based image classifier on the PlantVillage dataset
(or any dataset organised as:  dataset/<ClassName>/image.jpg)

Usage:
    python train_model.py --data_dir dataset --epochs 10 --batch_size 32

The trained model is saved to  model/plant_disease_model.h5
and the class-name list is saved to  model/class_names.txt
"""

import os
import argparse
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau

# ── constants ────────────────────────────────────────────────────────────────
IMG_SIZE   = (224, 224)
MODEL_DIR  = "model"
MODEL_PATH = os.path.join(MODEL_DIR, "plant_disease_model.h5")
CLASS_PATH = os.path.join(MODEL_DIR, "class_names.txt")


def build_model(num_classes: int) -> tf.keras.Model:
    """Return a compiled MobileNetV2 transfer-learning model."""
    base = MobileNetV2(
        input_shape=(*IMG_SIZE, 3),
        include_top=False,
        weights="imagenet",
    )
    # Freeze base initially
    base.trainable = False

    model = models.Sequential([
        base,
        layers.GlobalAveragePooling2D(),
        layers.BatchNormalization(),
        layers.Dense(256, activation="relu"),
        layers.Dropout(0.4),
        layers.Dense(num_classes, activation="softmax"),
    ])

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model


def get_generators(data_dir: str, batch_size: int):
    """Create train / validation image data generators."""
    train_datagen = ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=30,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        brightness_range=[0.8, 1.2],
        validation_split=0.2,
    )

    train_gen = train_datagen.flow_from_directory(
        data_dir,
        target_size=IMG_SIZE,
        batch_size=batch_size,
        class_mode="categorical",
        subset="training",
        shuffle=True,
    )

    val_gen = train_datagen.flow_from_directory(
        data_dir,
        target_size=IMG_SIZE,
        batch_size=batch_size,
        class_mode="categorical",
        subset="validation",
        shuffle=False,
    )

    return train_gen, val_gen


def fine_tune(model: tf.keras.Model, train_gen, val_gen, epochs: int):
    """Unfreeze top layers of MobileNetV2 for fine-tuning."""
    base = model.layers[0]
    base.trainable = True

    # Unfreeze only the last 30 layers
    for layer in base.layers[:-30]:
        layer.trainable = False

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )

    class_weights = compute_class_weights(train_gen)

    callbacks = [
        EarlyStopping(patience=5, restore_best_weights=True),
        ReduceLROnPlateau(factor=0.5, patience=3, min_lr=1e-7),
        ModelCheckpoint(MODEL_PATH, save_best_only=True, monitor="val_accuracy"),
    ]

    model.fit(
        train_gen,
        epochs=epochs,
        validation_data=val_gen,
        callbacks=callbacks,
        class_weight=class_weights,
    )


def compute_class_weights(train_gen):
    """Compute class weights to handle imbalanced dataset."""
    from collections import Counter
    import math
    counter = Counter(train_gen.classes)
    total = sum(counter.values())
    n_classes = len(counter)
    class_weights = {
        cls: total / (n_classes * count)
        for cls, count in counter.items()
    }
    return class_weights


def main():
    parser = argparse.ArgumentParser(description="Train plant disease classifier")
    parser.add_argument("--data_dir",   default="dataset", help="Path to dataset root")
    parser.add_argument("--epochs",     type=int, default=10,  help="Training epochs")
    parser.add_argument("--batch_size", type=int, default=32,  help="Batch size")
    parser.add_argument("--fine_tune_epochs", type=int, default=5, help="Fine-tune epochs")
    args = parser.parse_args()

    if not os.path.isdir(args.data_dir):
        raise FileNotFoundError(
            f"Dataset directory '{args.data_dir}' not found.\n"
            "Download the PlantVillage dataset and place it at that path."
        )

    os.makedirs(MODEL_DIR, exist_ok=True)

    print("── Loading data ──")
    train_gen, val_gen = get_generators(args.data_dir, args.batch_size)
    num_classes = len(train_gen.class_indices)
    print(f"   Classes found: {num_classes}")

    # Save class names
    class_names = [None] * num_classes
    for name, idx in train_gen.class_indices.items():
        class_names[idx] = name
    with open(CLASS_PATH, "w") as f:
        f.write("\n".join(class_names))
    print(f"   Class names saved → {CLASS_PATH}")

    print("\n── Phase 1: Transfer learning ──")
    model = build_model(num_classes)
    model.summary()

    # Compute class weights to fix tomato bias
    class_weights = compute_class_weights(train_gen)
    print(f"   Class weights computed — penalising over-represented classes.")

    callbacks_phase1 = [
        EarlyStopping(patience=4, restore_best_weights=True),
        ModelCheckpoint(MODEL_PATH, save_best_only=True, monitor="val_accuracy"),
    ]

    model.fit(
        train_gen,
        epochs=args.epochs,
        validation_data=val_gen,
        callbacks=callbacks_phase1,
        class_weight=class_weights,
    )

    print("\n── Phase 2: Fine-tuning ──")
    fine_tune(model, train_gen, val_gen, args.fine_tune_epochs)

    # Final evaluation
    loss, acc = model.evaluate(val_gen)
    print(f"\n✔  Validation accuracy: {acc * 100:.2f}%  |  Loss: {loss:.4f}")
    print(f"✔  Model saved → {MODEL_PATH}")


if __name__ == "__main__":
    main()
