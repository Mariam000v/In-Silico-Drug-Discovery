# In Silico Drug Discovery

## In silico investigation of therapeutic targets for potential treatment of pneumonia caused by *Pseudomonas aeruginosa*

*Structural Bioinformatics and Drug Discovery · Nile University · Spring 2025 · Group project*

[Illustrated report (PDF)](docs/Report.pdf) · [Presentation (PDF)](docs/Presentation.pdf) · [Score table](analysis/scores.csv) · [Python summary](analysis/summarize_scores.py)

## Abstract

Antibiotic resistance complicates the treatment of pneumonia caused by *Pseudomonas aeruginosa*. This study compared predicted ligand binding across three proteins selected by the project team through a literature review, namely LasB, MexL and PhzA1. Experimental structures were available for LasB and MexL, while PhzA1 was modeled using SWISS-MODEL. A library of 89 ligands provided by the teaching team was screened using AutoDock Vina. The five highest-ranked ligands for each protein were examined using PyMOL and PLIP.

A different ligand ranked first for each protein. Among the five leading candidates, docking scores varied least for LasB and most for PhzA1. These findings support further evaluation of the shortlisted compounds. Experimental studies would be needed to establish whether they inhibit the proteins or have antibacterial activity.

## Biological rationale

The literature review connected two aspects of *Pseudomonas aeruginosa* pneumonia, lung tissue injury and the difficulty of antibiotic treatment.

- **LasB** was selected for its role as a secreted protease associated with tissue damage.
- **MexL** was selected because its regulatory role links drug efflux and phenazine production.
- **PhzA1** was selected for its involvement in phenazine biosynthesis. The group report discussed how pyocyanin can contribute to airway epithelial injury and disruption of host immune responses.

The three proteins were evaluated separately. Whether a combined approach would improve treatment remains an open question. The [report discussion](docs/Report.pdf#page=3) includes the literature behind these choices.

## Protein structures

Experimental structures for LasB and MexL were obtained from the RCSB Protein Data Bank. For PhzA1, a homology model was built with **SWISS-MODEL**. The quality profile shows how confidence varies along the modeled sequence.

| PhzA1 homology model | Model quality assessment |
| :---: | :---: |
| ![PhzA1 ribbon model from SWISS-MODEL](figures/model.jpg) | ![Local quality estimates across the PhzA1 sequence and model quality metrics](figures/quality.png) |

*Figure 1. Selected panels from Figure 2 of the group report.*

## Molecular docking and visualization

The ligand library was screened against each protein using **AutoDock Vina**. Five ligands per target were shortlisted for visual inspection. **PyMOL** was used to examine the three-dimensional structures, and **PLIP** was used to review predicted protein–ligand interactions.

| A · LasB (provisional) | B · MexL (provisional) | C · PhzA1 |
| :---: | :---: | :---: |
| ![PyMOL ribbon representation, panel A](figures/panel-a.jpg) | ![PyMOL ribbon representation, panel B](figures/panel-b.jpg) | ![PyMOL ribbon representation, panel C](figures/panel-c.jpg) |

*Figure 2. PyMOL views of the three proteins, in the original panel order from Figure 3 of the group report.*

## Comparison of docking scores

The ranges below cover the five shortlisted ligands for each protein. More negative scores indicate more favorable predicted binding within a target’s docking model.

| Target | Structure source | Reported score range (kcal/mol) |
| --- | --- | ---: |
| LasB | Experimental structure | −8.9 to −8.6 |
| MexL | Experimental structure | −10.7 to −10.1 |
| PhzA1 | Homology model | −8.5 to −7.5 |

*Source: Group report, Table 1. Scores are reproduced from the original coursework.*

## Conclusion

A different ligand ranked first for each protein. The five shortlisted scores were most closely grouped for LasB and most widely spread for PhzA1. Differences in the protein structures, including the use of a homology model for PhzA1, limit direct comparisons across targets. The scores alone cannot establish protein inhibition or effectiveness against pneumonia.

## Project materials

The report and slides are condensed editions adapted from the group submission. The PyMOL panels retain their original order because the source caption repeats a target label.

The [score table](analysis/scores.csv) contains the five shortlisted values per protein from Table 1, without compound identifiers. The Python summary was added during portfolio preparation. It calculates the minimum, median, maximum and span from the saved values. No new docking was performed.

```bash
python3 analysis/summarize_scores.py
```
