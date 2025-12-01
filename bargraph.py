import matplotlib.pyplot as plt
import numpy as np
import sys

# Try to import the evaluation function from the project
try:
    from evoluation_pipeline import evaluate_system
except Exception:
    evaluate_system = None


def plot_grouped_bar(accuracy, success, time_taken, title="Translation Evaluation Metrics"):
    num_cases = len(accuracy)
    x = np.arange(num_cases)
    bar_width = 0.25

    plt.figure(figsize=(10, 5))

    plt.bar(x - bar_width, accuracy, width=bar_width, color='#1f77b4', edgecolor='black', label='Accuracy (%)')
    plt.bar(x, success, width=bar_width, color='#ff7f0e', edgecolor='black', label='Execution Success (%)')
    plt.bar(x + bar_width, time_taken, width=bar_width, color='#2ca02c', edgecolor='black', label='Translation Time (s)')

    plt.xlabel('Test Cases')
    plt.ylabel('Metrics')
    plt.title(title)
    plt.xticks(x, [f'TC-{i+1}' for i in range(num_cases)])
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # Run evaluation (if available) or exit with message
    if evaluate_system is None:
        print('evaluate_system() not importable from evoluation_pipeline.py. Make sure that file exists and is executable.')
        sys.exit(1)

    accuracy, success, time_taken = evaluate_system()

    if not accuracy:
        print('No evaluation results (no matching testcases).')
        sys.exit(0)

    print('\n--- Evaluation Results ---')
    for i in range(len(accuracy)):
        print(f'Test {i+1}: Accuracy={accuracy[i]}%, Success={success[i]}%, Time={time_taken[i]}s')

    avg_acc = sum(accuracy)/len(accuracy)
    avg_succ = sum(success)/len(success)
    avg_time = sum(time_taken)/len(time_taken)

    print(f'\nAverage Accuracy: {avg_acc:.2f}%')
    print(f'Average Success Rate: {avg_succ:.2f}%')
    print(f'Average Translation Time: {avg_time:.2f}s')

    plot_grouped_bar(accuracy, success, time_taken)
