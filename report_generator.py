def generate_report(results, best_model, save_path="report.txt"):
    """
    自动生成报告
    """
    with open(save_path, "w") as f:
        f.write("AI Agent Model Report\n")
        f.write("====================\n\n")
        for model, score in results.items():
            f.write(f"{model} : {score:.4f}\n")
        f.write("\nBest Model: " + best_model + "\n")
    print(f"Report saved as {save_path}")