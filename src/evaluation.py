def evaluate(nodes, assignment, devices):
    dmap = {d["name"]: d for d in devices}
    lat = en = risk = 0

    for _, n in nodes.iterrows():
        d = dmap[assignment[n["node_id"]]]
        lat += d["latency_factor"] * n["compute"]
        en += d["energy_factor"] * n["memory"]
        risk += d["failure_rate"] * n["compute"]

    n = len(nodes)
    return {
        "avg_latency": lat/n,
        "avg_energy": en/n,
        "avg_risk": risk/n
    }