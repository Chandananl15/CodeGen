# pipeline_pe.py (Industrial Connector: Preprocess + Encoder)

import torch
from preprocess_pipeline import preprocess_pipeline, graph_to_embeddings
from encoder_pipeline import CodeEncoder

# ------------------- Full Pipeline -------------------
def run_pipeline(lang, code_snippet):
    # 1. Preprocessing
    graph, imports = preprocess_pipeline(lang, code_snippet)
    embeddings = graph_to_embeddings(graph)  # shape: [nodes, features]

    # Convert to PyTorch tensor for Encoder
    seq_len, feature_dim = embeddings.shape
    batch_size = 1
    embeddings_tensor = torch.tensor(
        embeddings, dtype=torch.float32
    ).view(seq_len, batch_size, feature_dim)

    # 2. Encoder
    encoder = CodeEncoder(input_dim=feature_dim, hidden_dim=128, num_heads=4, num_layers=2)
    semantic_repr = encoder(embeddings_tensor)

    return semantic_repr, imports, graph

# ------------------- Example Usage -------------------
if __name__ == "__main__":
    # Example: simple Python code
    code_snippet = """def add(a, b):
    return a + b
"""

    lang = "python"

    semantic_repr, imports, graph = run_pipeline(lang, code_snippet)

    print("\n--- Pipeline Output (Preprocess + Encoder) ---")
    print("Semantic Representation Shape:", semantic_repr.shape)
    print("Dependencies / Imports:", imports)
    print("AST Nodes:", graph.number_of_nodes())
    print("AST Edges:", graph.number_of_edges())
