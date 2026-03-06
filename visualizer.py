import matplotlib.pyplot as plt

def plot_accuracy(results, save_path="accuracy_chart.png"):
    """
    可视化各模型准确率并保存图表
    """
    models = list(results.keys())
    scores = list(results.values())

    plt.figure(figsize=(6,4))
    plt.bar(models, scores, color=['skyblue','lightgreen','salmon'])
    plt.ylim(0,1)
    plt.ylabel("Accuracy")
    plt.title("Model Accuracy Comparison")
    for i, v in enumerate(scores):
        plt.text(i, v + 0.01, f"{v:.2f}", ha='center')
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Accuracy chart saved as {save_path}")