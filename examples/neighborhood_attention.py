"""Illustrative graph neighborhood attention; synthetic values only.

This standalone example is not the unpublished research model.
"""
import math

def attention(query, keys, values):
    if not keys or len(keys) != len(values):
        raise ValueError("Expected one value per key.")
    logits = [sum(a*b for a,b in zip(query, key)) / math.sqrt(len(query))
              for key in keys]
    peak = max(logits)
    weights = [math.exp(x-peak) for x in logits]
    total = sum(weights)
    return [sum(w * v[j] for w, v in zip(weights, values)) / total
            for j in range(len(values[0]))]

if __name__ == "__main__":
    print(attention([1, 0], [[1, 0], [0, 1]], [[2, 0], [0, 2]]))

# Portfolio provenance: DN-2026-AG-74F2
