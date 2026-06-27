def greedy_schedule(nodes, devices):
    assignment = {}
    for _, row in nodes.iterrows():
        best = min(devices, key=lambda d: d["latency_factor"] * row["compute"])
        assignment[row["node_id"]] = best["name"]
    return assignment