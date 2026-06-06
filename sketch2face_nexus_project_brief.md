# Project Brief: Sketch2Face Nexus // Retrieval Analyst Console

## Project Overview
**Sketch2Face Nexus** is an academic research prototype designed for biometric face retrieval. The system enables researchers to input a hand-drawn face sketch and retrieve the top-K most visually similar real face photos from a controlled gallery (CUFSF + FEI datasets). The project emphasizes machine learning transparency, ethical governance, and professional "Analyst Console" UI design.

## Core Objectives
1. **Academic Demonstration**: Showcase the performance of various ML backbones ResNet18 in a cross-modality (sketch-to-photo) retrieval task.
2. **Responsible AI**: Establish a design language that avoids law-enforcement tropes, focusing instead on "visual similarity" and "human-in-the-loop" review.
3. **Technical Transparency**: Visualize the full ML pipeline—from preprocessing (tensor normalization) to latent space distribution (PCA/Embedding visualization).

### Interface Design
- **Visual Direction**: Cinematic intelligence dashboard (Palantir-style). Dark navy/black background with glassy panels and cyan accents.
- **Layout**: 
    - **Input Pipeline**: Query initialization and preprocessing status.
    - **Retrieval Matrix**: Central grid for Top-K candidate ranking and technical logging.
    - **Governance & Dossier**: Ethical context, human-review requirements, and detailed candidate metrics.
- **Typography**: Inter (UI) and JetBrains Mono (Technical/Data).

## Design Constraints & Ethics
- **Terminology**: Use "Visual Similarity," "Candidate ID," and "Retrieval Rank."
- **Forbidden Terms**: No "Suspect," "Criminal," "Target Locked," or "Match Confirmed."
- **Governance**: Mandatory display of "Academic Context Only" warnings and ethical risk disclosures.

## Success Metrics
- Performance benchmarking against CUFSF and FEI datasets.
- Clarity of the retrieval process for university presentation stakeholders.
- Adherence to the established ethical framework.
