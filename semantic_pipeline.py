"""
Module 4 - Semantic Preservation (Industrial Connector)
This integrates semantic preservation into the Encoder-Decoder pipeline.
"""

import torch
import torch.nn as nn
import torch.nn.functional as F

# ----------- GNN for AST/CFG Embeddings -----------
class GNNEncoder(nn.Module):
    def __init__(self, input_dim, hidden_dim):
        super(GNNEncoder, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)

    def forward(self, node_embeddings):
        h = F.relu(self.fc1(node_embeddings))
        h = self.fc2(h)
        graph_emb = torch.mean(h, dim=0)  # pooled graph embedding
        return graph_emb

# ----------- Contrastive Loss -----------
def contrastive_loss(src_emb, tgt_emb):
    cos_sim = F.cosine_similarity(src_emb, tgt_emb, dim=0)
    return 1 - cos_sim  # closer = better

# ----------- Execution Feedback -----------
def execution_feedback(generated_code, penalty=0.5):
    # Placeholder: integrate real unit testing framework here
    return penalty if "return" not in generated_code else 0.0

# ----------- Industrial Pipeline Connector -----------
class SemanticPreserver:
    def __init__(self, gnn_input_dim=64, gnn_hidden_dim=128, lambda_sem=0.2):
        self.gnn = GNNEncoder(gnn_input_dim, gnn_hidden_dim)
        self.lambda_sem = lambda_sem

    def compute_loss(self, src_graph_emb, tgt_graph_emb, decoder_loss, generated_code):
        # Graph embeddings
        src_emb = self.gnn(src_graph_emb)
        tgt_emb = self.gnn(tgt_graph_emb)

        # Semantic loss
        sem_loss = contrastive_loss(src_emb, tgt_emb)

        # Optional feedback
        penalty = execution_feedback(generated_code)
        sem_loss = sem_loss + penalty

        # Total loss
        total_loss = decoder_loss + self.lambda_sem * sem_loss
        return total_loss, sem_loss

# ----------- Example Usage in Pipeline -----------
if __name__ == "__main__":
    # Dummy embeddings from preprocessing/encoder
    src_graph = torch.rand((10, 64))  # 10 AST nodes
    tgt_graph = torch.rand((12, 64))  # 12 AST nodes

    # Dummy decoder loss from training
    decoder_loss = torch.tensor(0.8)

    # Generated code (placeholder)
    generated_code = "int add(int a,int b){ return a+b; }"

    # Run semantic preservation module
    sem_module = SemanticPreserver()
    total_loss, sem_loss = sem_module.compute_loss(src_graph, tgt_graph, decoder_loss, generated_code)

    print("Semantic Loss:", sem_loss.item())
    print("Total Training Loss (Decoder + Semantic):", total_loss.item())
