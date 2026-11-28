# Protein language models and geometric deep learning

Research portfolio | Deveshwar Naskar | 2026

## Research question
Can structural information complement pretrained protein sequence representations for native antibody sequence reconstruction? This project explores protein language models (ESM-2), graph attention (GATv2) and structural priors from ProteinMPNN in PyTorch.

## Research methodology
- Represent structural neighborhoods as graphs of residues.
- Compare graph-conditioned models with matched non-graph controls.
- Evaluate residue recovery on development data, with controlled ablations and attention to data separation.
- Distinguish sequence reconstruction from experimentally demonstrated binding, specificity or function.

This portfolio documents the research direction, not a release of the underlying unpublished implementation, trained weights or datasets. It makes no claim of improved biological performance or a peer-reviewed publication.

## Background
- ESM: https://github.com/facebookresearch/esm
- GATv2: https://arxiv.org/abs/2105.14491
- ProteinMPNN: https://github.com/dauparas/ProteinMPNN

The illustrative script is a newly prepared, synthetic-data example of graph attention, not the original research model. See LICENSE for original contributions; external dependencies retain their own licenses.
