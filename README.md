# Fusion-DC results verified against the manuscript

Run these notebooks from this directory with Python 3.9 or later. The reconstruction notebook also requires NumPy.

- [Fusion_DC_examples.ipynb](Fusion_DC_examples.ipynb) checks 72 case-level mesh metrics against 18 archived group means. The Fusion-DC SSIM and relative forward residual means at all three resolutions agree with the published values on page 17. The notebook also recomputes the fixed-placement tank voltage-difference norm from the ten original acquisitions. Its mean and sample standard deviation are 0.10587 and 0.00082, as reported on page 19.
- [Fusion_DC_reconstruction.ipynb](Fusion_DC_reconstruction.ipynb) replays the Fusion-DC update for four nominal-mesh cases using the supplied Jacobian and archived GN and MLP-Mixer prior arrays. It verifies the four absolute and relative forward residuals against the mesh-refinement supplementary data.

The fixed-placement endpoint is the norm of the measured voltage difference, calculated using the mean empty-tank reference. The mesh replay starts from saved prior arrays. The included tank files support the voltage-difference statistic.
