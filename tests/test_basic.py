from data_generator import generate_graph

def test():
    n,_ = generate_graph(10)
    assert len(n)==10