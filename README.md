# Fusion-DC

**A Reconstruction Method for Electrical Impedance Tomography Integrating Learning Priors and Measurement-Consistency Constraints**

## Overview

Fusion-DC is a hybrid image reconstruction method for electrical impedance tomography (EIT) that integrates learning-based priors with physics-based measurement-consistency constraints.

The method combines the representation capability of an MLP-Mixer with the structural information provided by a Gauss–Newton (GN) reconstruction. A Jacobian-based data-consistency update is subsequently applied to improve agreement between the reconstructed conductivity distribution and the measured boundary voltages.

This repository provides selected research data, reconstruction examples and analysis tools associated with the Fusion-DC study.

## Method

The Fusion-DC framework consists of three main components:

- **Learning-based prior:** An MLP-Mixer learns the mapping from boundary voltage measurements to conductivity distributions.
- **GN-guided prior fusion:** A Gauss–Newton reconstruction provides complementary structural information to guide prior fusion.
- **Measurement-consistency update:** A regularised Jacobian-based correction reduces the forward residual while limiting deviations from the fused prior.

## Repository Structure

| File or directory | Description |
| --- | --- |
| [`data/cylinder_replay/`](data/cylinder_replay/) | Representative cylindrical reconstruction cases |
| [`data/fixed_placement/`](data/fixed_placement/) | Repeated voltage measurements under a fixed experimental configuration |
| [`data/mesh_refinement/`](data/mesh_refinement/) | Reconstruction metrics at different forward mesh resolutions |
| [`fusion_dc.py`](fusion_dc.py) | Fusion-DC reconstruction routines |
| [`analysis.py`](analysis.py) | Numerical and statistical analysis functions |
| [`Fusion_DC_examples.ipynb`](Fusion_DC_examples.ipynb) | Mesh refinement and experimental repeatability analysis |
| [`Fusion_DC_reconstruction.ipynb`](Fusion_DC_reconstruction.ipynb) | Fusion-DC reconstruction examples |

## Data Description

### Cylindrical Reconstruction

Representative cylindrical cases are provided to demonstrate
the Fusion-DC reconstruction procedure using the supplied
Jacobian matrix and precomputed GN and MLP-Mixer priors.
Additional data are included to analyse the effect of the
measurement-consistency correction.

### Simulation Results

Simulation results are provided for the comparison of
learning-based networks and reconstruction methods across
cylindrical and maize-ear configurations, corresponding
to Tables 1 and 2 of the manuscript.

### Parameter Calibration

Calibration data are provided to investigate the influence
of the fusion weight α and the regularisation parameter β
on reconstruction performance and measurement consistency.

### Maize-Ear Measurements

Measured boundary voltage data from maize-ear experiments
are provided to support the experimental evaluation of
electrical impedance tomography under complex geometrical
conditions.

### Mesh Refinement

Reconstruction metrics obtained at three forward mesh
resolutions are provided to investigate the influence of
mesh refinement on reconstruction performance and
measurement consistency.

### Experimental Repeatability

Repeated voltage measurements acquired under a fixed tank
configuration are provided to evaluate measurement
repeatability using the voltage-difference norm.

### Tank Target Experiments

Experimental acquisitions and quantitative evaluation
results are provided for tank experiments involving
different target configurations, positions and sizes.
## Getting Started

### Requirements

- Python 3.9 or later
- NumPy
- Jupyter Notebook

### Running the examples

Open and run the following notebooks from the repository root.

- **[`Fusion_DC_examples.ipynb`](Fusion_DC_examples.ipynb)**  
  Demonstrates mesh refinement analysis and the statistical evaluation of repeated voltage measurements.

- **[`Fusion_DC_reconstruction.ipynb`](Fusion_DC_reconstruction.ipynb)**  
  Demonstrates the Fusion-DC update using representative cylindrical cases and evaluates the corresponding forward residuals.

## Scope

The reconstruction examples use precomputed priors and focus on prior fusion and measurement-consistency correction. The full neural network training pipeline is outside the scope of this repository.
