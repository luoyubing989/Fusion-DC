# Raw acquisitions for supplementary tank target tests

The four folders contain 50 acquisition CSVs from the position, polarity, and rod-size experiments on pp. 19–20. Each target condition and each shared empty-tank reference group has five acquisitions.

The manifests give the relative file path, repeat number, acquisition settings, and SHA-256 for each file. Each CSV has 208 channel rows and four software-output voltage columns. Subtract the mean of the empty-tank third columns from the target third column to obtain the measured voltage difference.

See the [derived endpoints](../tank_target_endpoints) for angle errors from GN and Fusion and for sector responses and rod equivalent diameters from Fusion-DC. The [fixed-placement data](../fixed_placement) contain a separate repeated acquisition batch.
