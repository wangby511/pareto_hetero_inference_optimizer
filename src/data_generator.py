import numpy as np
import pandas as pd

def generate_graph(n=25, seed=0):
    np.random.seed(seed)
    nodes = pd.DataFrame({
        "node_id": range(n),
        "compute": np.random.rand(n)*10,
        "memory": np.random.rand(n)*5
    })
    edges = [(i, i+1) for i in range(n-1)]
    return nodes, pd.DataFrame(edges, columns=["src","dst"])