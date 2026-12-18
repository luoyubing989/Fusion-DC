# Nominal-mesh cylinder replay

The four records are S1–S4 of the forward-mesh study (IDs 1648, 0602, 0783, 0355). Their target vectors and nominal paired voltages were checked against the archived reconstructions before extracting the GN and Mixer priors. The copy of the nominal-FEM raw Jacobian has SHA-256 3fb4291252029574a475450e177ee54c768604b218f50a7b801c017418d27810.

nominal_cases.npz contains delta_v (4, 208), target, gn and mixer (each 4, 13636), and ids (case order). jacobian.npy is (208, 13636) on the same model scale as delta_v. The held-fixed neural network and GN calculation are represented by their saved prior arrays. The notebook computes fusion and DC and checks the residuals against case_metrics.csv.
