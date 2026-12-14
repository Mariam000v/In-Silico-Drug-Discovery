# In Silico Drug Discovery

## In silico investigation of therapeutic targets for potential treatment of pneumonia caused by *Pseudomonas aeruginosa*

*Structural Bioinformatics and Drug Discovery · Nile University · Spring 2025 · Group project*

**How did predicted ligand binding differ across three protein targets investigated in the context of pneumonia caused by *Pseudomonas aeruginosa*?**

The project team selected **LasB, PhzA1 and MexL** through a literature review. The teaching team supplied a library of **89 ligands** for comparison across the three proteins.

## Protein structures

Experimental structures for LasB and MexL were obtained from the RCSB Protein Data Bank. For PhzA1, a homology model was built with **SWISS-MODEL**. The quality profile shows how confidence varies along the modeled sequence.

| PhzA1 homology model | Model quality assessment |
| :---: | :---: |
| ![PhzA1 ribbon model from SWISS-MODEL](figures/model.jpg) | ![Local quality estimates across the PhzA1 sequence and model quality metrics](figures/quality.png) |

*Figure 1. Selected panels from Figure 2 of the group report.*

## Molecular docking and visualization

The ligand library was screened against each protein using **AutoDock Vina**. Five ligands per target were shortlisted for visual inspection. **PyMOL** was used to examine the three-dimensional structures, and **PLIP** was used to review predicted protein–ligand interactions.

| A | B | C |
| :---: | :---: | :---: |
| ![PyMOL ribbon representation, panel A](figures/panel-a.jpg) | ![PyMOL ribbon representation, panel B](figures/panel-b.jpg) | ![PyMOL ribbon representation, panel C](figures/panel-c.jpg) |

*Figure 2. PyMOL views of the three proteins, in the original panel order from Figure 3 of the group report.*

## Comparison of docking scores

The ranges below cover the five shortlisted ligands for each protein. More negative scores indicate more favorable predicted binding within a target’s docking model.

| Target | Structure source | Reported score range (kcal/mol) |
| --- | --- | ---: |
| LasB | Experimental structure | −8.9 to −8.6 |
| PhzA1 | Homology model | −8.5 to −7.5 |
| MexL | Experimental structure | −10.7 to −10.1 |

*Source: Group report, Table 1. Scores are reproduced from the original coursework.*

## Conclusion

A different ligand ranked first for each protein. The five shortlisted scores were most closely grouped for LasB and most widely spread for PhzA1. Differences in the protein structures, including the use of a homology model for PhzA1, limit direct comparisons across targets. The scores alone cannot establish protein inhibition or effectiveness against pneumonia.
