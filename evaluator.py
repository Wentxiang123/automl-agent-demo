# evaluator.py
from sklearn.metrics import accuracy_score

def evaluate_sklearn(model, X_test, y_test):
    preds = model.predict(X_test)
    return accuracy_score(y_test, preds)

def evaluate_tensorflow(model, X_test, y_test):
    _, acc = model.evaluate(X_test, y_test, verbose=0)
    return acc