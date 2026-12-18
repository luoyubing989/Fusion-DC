# Maize-ear measured voltage inputs

The archive contains 22 time-difference pairs at 2000 Hz, assembled from 25 acquisition files. Some pairs share a reference.

- acquisitions/ contains the 208 × 4 acquisition CSVs.
- pairs.csv lists each pair ID, acquisition settings, relative reference and current file paths, and SHA-256 hashes. file_label_group is the grouping label in the acquisition archive.
- voltage_differences.csv contains one row per pair and 208 channel columns in acquisition order. Each difference is the current file's third column minus the reference file's third column, on the acquisition scale.

Run the maize-ear section of [Fusion_DC_examples.ipynb](../../Fusion_DC_examples.ipynb) to compute the differences from the acquisition files.
