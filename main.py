from data_loader import load_dataset
from agent import run_agent
from visualizer import plot_accuracy
from report_generator import generate_report

def main():
    X_train, X_test, y_train, y_test = load_dataset()

    results, best_model = run_agent(X_train, X_test, y_train, y_test)

    print("\nModel Results:")
    for model, score in results.items():
        print(f"{model} : {score:.4f}")

    print("\nBest Model:", best_model)

    # 可视化
    plot_accuracy(results)

    # 生成报告
    generate_report(results, best_model)

if __name__ == "__main__":
    main()