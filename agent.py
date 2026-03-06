# agent.py
from model_trainer import *
from evaluator import *

def run_agent(X_train, X_test, y_train, y_test):
    results = {}

    # Logistic Regression
    model1 = train_logistic(X_train, y_train)
    acc1 = evaluate_sklearn(model1, X_test, y_test)
    results["Logistic Regression"] = acc1

    # Random Forest
    model2 = train_random_forest(X_train, y_train)
    acc2 = evaluate_sklearn(model2, X_test, y_test)
    results["Random Forest"] = acc2

    # Neural Network
    model3 = train_neural_network(X_train, y_train)
    acc3 = evaluate_tensorflow(model3, X_test, y_test)
    results["Neural Network"] = acc3

    # 找到最优模型
    best_model = max(results, key=results.get)

    return results, best_model