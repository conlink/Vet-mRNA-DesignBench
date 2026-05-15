# Project Status

Last updated: 2026-05-15

## Current State

Phase 1 is complete. The repository has an installable Python package skeleton, responsible-use documentation, toy synthetic examples, placeholder test coverage, and a public GitHub repository.

Validation completed:

- `pip install -e .` passes.
- `pip install -e .[dev]` passes.
- `pytest` passes with 8 tests.
- `python -m vet_mrna_designbench.cli --version` reports `vet-mrna, version 0.1.0`.

## GitHub Issue Roadmap

| Phase | Issue | Focus |
| --- | --- | --- |
| Phase 2 | #1 | FASTA parsing and CDS validation |
| Phase 3 | #2 | GC and codon usage analysis |
| Phase 4 | #3 | Motif scanning and transparent scoring |
| Phase 5 | #6 | HTML report generation |
| Phase 6 | #4 | CLI analyze command |
| Phase 7 | #5 | Bilingual documentation and responsible-use docs |

## Execution Order

Work should continue in phase order: Phase 2, Phase 3, Phase 4, Phase 5, Phase 6, then Phase 7.

Each phase should be implemented in a focused change set, tested before moving forward, and kept inside the responsible-use boundary described in `docs/responsible_use.md` and `SECURITY.md`.

## Responsible-Use Guardrails

- Do not implement vaccine efficacy prediction.
- Do not provide wet-lab protocols, animal study plans, immunization schedules, challenge-study designs, LNP formulation details, or transfection SOPs.
- Do not include real pathogen sequences or pathogen-specific optimization.
- Do not claim that scores predict expression level, immunogenicity, safety, manufacturability, in vivo performance, or vaccine efficacy.
- Keep all examples toy, synthetic, and clearly labeled.
