# encoder_pipeline.py (Industrial / Pipeline)

import torch
import torch.nn as nn

class CodeEncoder(nn.Module):
    def __init__(self, input_dim=64, hidden_dim=128, num_heads=4, num_layers=2):
        super(CodeEncoder, self).__init__()
        self.embedding = nn.Linear(input_dim, hidden_dim)
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=hidden_dim, nhead=num_heads, dim_feedforward=hidden_dim*4
        )
        self.transformer_encoder = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)

    def forward(self, x):
        x = self.embedding(x)           # Project input features
        x = self.transformer_encoder(x) # Encode semantics
        return x  # shape: [seq_len, batch, hidden_dim]

# ------------------- Example Pipeline -------------------
if __name__ == "__main__":
    # Example: preprocessing gave embeddings [num_nodes, batch, feature_dim]
    seq_len = 20
    batch_size = 1
    input_dim = 64

    dummy_embeddings = torch.rand(seq_len, batch_size, input_dim)

    encoder = CodeEncoder(input_dim=64, hidden_dim=128, num_heads=8, num_layers=4)
    semantic_repr = encoder(dummy_embeddings)

    print("\n--- Industrial Encoder Output ---")
    print("Encoded semantic representation shape:", semantic_repr.shape)
