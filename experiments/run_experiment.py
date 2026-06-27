import sys, os
sys.path.append("src")

from data_generator import generate_graph
from baseline import greedy_schedule
from model import optimize
from evaluation import evaluate
from visualization import plot

def main():
    nodes, edges = generate_graph()

    devices = [
        {"name":"GPU_A","latency_factor":0.8,"energy_factor":1.2,"failure_rate":0.02},
        {"name":"GPU_B","latency_factor":1.0,"energy_factor":1.0,"failure_rate":0.03},
        {"name":"CPU","latency_factor":1.5,"energy_factor":0.6,"failure_rate":0.01},
    ]

    base = greedy_schedule(nodes, devices)
    opt, hist = optimize(nodes, devices)

    print("Baseline:", evaluate(nodes, base, devices))
    print("Optimized:", evaluate(nodes, opt, devices))

    os.makedirs("outputs", exist_ok=True)
    plot(hist, "outputs/trace.png")

if __name__ == "__main__":
    main()