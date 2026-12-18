# Nominal-mesh cylinder replay

The four records are S1–S4 of the forward-mesh study, with IDs 1648, 0602, 0783, and 0355. The reconstruction notebook combines the saved GN and MLP-Mixer priors, applies data consistency, and reports forward residuals.

- nominal_cases.npz contains paired differential voltages (delta_v, 4 × 208), conductivity targets and priors (target, gn, and mixer, each 4 × 13636), and case IDs (ids).
- jacobian.npy is the nominal FEM Jacobian (208 × 13636), in the same model scale as delta_v. SHA-256: 3fb4291252029574a475450e177ee54c768604b218f50a7b801c017418d27810.
