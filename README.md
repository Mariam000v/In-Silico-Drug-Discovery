# NileUniversity_DrugDiscovery

In Silico Investigation of Therapeutic Targets for A Potential Treatment of
Pneumonia Caused by Pseudomonas aeruginosa
Authors: Fatma Ali Allam, Aliaa Akram El Attar, Mariam Ashraf Mohamed
Project Type: Computational Drug Discovery / Molecular Docking
Course: Structural Bioinformatics and Drug Discovery-2025SPRG
Tools Used: SWISS-MODEL, PyMOL, AutoDock Vina, PLIP

Overview
This project explores a multi-target strategy to combat pneumonia caused by Pseudomonas aeruginosa, a multidrug-resistant pathogen and a major cause of hospital-acquired infections. We investigated three key proteins involved in virulence and resistance: LasB, PhzA1, and MexL as potential drug targets.

Methodology
Target Selection

LasB: a tissue-degrading elastase

PhzA1: involved in pyocyanin biosynthesis

MexL: regulates efflux pumps and phenazine production

Structure Preparation

LasB & MexL structures were retrieved from RCSB PDB.

PhzA1 3D model was built using homology modeling (SWISS-MODEL).

Ligand Library

89 preformatted ligands (.pdbqt) were used for docking.

Molecular Docking

AutoDock Vina was used to dock each ligand to the three targets.

Top 5 ligands for each protein were selected based on binding affinity.

Visualization

PyMOL and PLIP were used to analyze protein-ligand interactions.

Key Results
Target	Best Ligand	Binding Energy (kcal/mol)
MexL	cpd-mini73	-10.7
LasB	cpd-mini85	-8.9
PhzA1	cpd-mini16	-8.5

Docking results suggest that all three proteins exhibit favorable interactions with multiple ligands, supporting their potential as therapeutic targets.

Conclusion
Simultaneously targeting MexL, PhzA1, and LasB could reduce antibiotic resistance and virulence in P. aeruginosa, offering a promising therapeutic approach for treating pneumonia.

Further validation through in vitro and in vivo studies is recommended to assess efficacy and drugability.

Folder Contents
structures/ — PDB and modeled protein structures

ligands/ — Docking-ready ligand files

docking_results/ — AutoDock Vina output files

visualization/ — PyMOL figures and PLIP interaction maps

phzA1_model/ — Homology model data and validation plots

References
Key references include:

Liao et al. (2022), Front. Cell. Infect. Microbiol.

Everett & Davies (2021), Drug Discovery Today

Avakh et al. (2023), Antibiotics

