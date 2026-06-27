def score(node, device):
    return (
        device["latency_factor"] * node["compute"]
        + device["energy_factor"] * node["memory"]
        + device["failure_rate"] * node["compute"] * 2
    )

def optimize(nodes, devices):
    assignment = {}
    history = []
    for _, node in nodes.iterrows():
        best = None
        best_score = 1e9
        for d in devices:
            s = score(node, d)
            if s < best_score:
                best_score = s
                best = d["name"]
        assignment[node["node_id"]] = best
        history.append(best_score)
    return assignment, history