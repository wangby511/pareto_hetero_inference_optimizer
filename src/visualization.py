import matplotlib.pyplot as plt

def plot(history, path):
    plt.plot(history)
    plt.title("Optimization Trace")
    plt.savefig(path)
    plt.close()