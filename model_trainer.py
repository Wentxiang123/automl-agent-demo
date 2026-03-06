# model_trainer.py
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import tensorflow as tf

# 传统 ML 模型
def train_logistic(X_train, y_train):
    print("Training Logistic Regression...")
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)
    return model

def train_random_forest(X_train, y_train):
    print("Training Random Forest...")
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    return model

# 神经网络模型
def train_neural_network(X_train, y_train):
    print("Training Neural Network...")
    input_dim = X_train.shape[1]
    num_classes = len(set(y_train))

    model = tf.keras.Sequential([
        tf.keras.layers.Dense(32, activation="relu", input_shape=(input_dim,)),
        tf.keras.layers.Dense(16, activation="relu"),
        tf.keras.layers.Dense(num_classes, activation="softmax")
    ])

    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    model.fit(X_train, y_train, epochs=30, verbose=0)

    return model