# CHANGELOG

## v0.0.6: 2026-12-21
- Pinned the Djerba requirement to v1.13.4, and ported the relevant changes from Djerba v1.13.2/3/4
- Genomic landscape plugin: updated `OncoTree.json` to `oncotree_2025_10_03`.
- Genomic landscape plugin: support merged `tcga_code` values (e.g. `luad|lusc`).
- Expression helper: transform GEP TPM values to log2(TPM + 0.001), rounded to 4 decimals, before comparison with RODiC TPM-data, which is stored on that scale.
- Expression helper: genes with no variation in the TCGA pool are reported as NA instead of the 50th percentile.
- Expression helper: genes whose symbol is not in the TCGA comparator are matched by Ensembl ID instead, using the RODiC annotation file `ensembl_conversion_hg38_v23.txt`.
- Expression helper: write genes not found in the TCGA comparator to `data_expression_tcga_unmatched.txt`. SNV/indel and CNV plugins log a warning for each reported gene with no expression value (displayed as NA).
- Expression helper: added a warning when gene IDs in the sample GEP results are not found in the GEP reference.
- Expression helper: updated GEP reference to TPM (`gep_reference_tpm.txt.gz`).
- Expression helper: Removed dependency on provenance_reader
- GCGI-1808: Updated OncoKB links to _TERT_ promoter mutations.
- Reinstated purity reporting thresholds in the genomic landscape plugin: HRD requires purity >=50% for FFPE samples and >=30% otherwise; MSI requires purity >=50%. Purity is read from the `cnv_purple` plugin's `purity_ploidy.json`, or the `purity` config parameter.


## v0.0.5: 2026-08-24
- Pinned the Djerba requirement to v1.13.0.
- Changed requirements to Python >=3.13.0 and oncokb-annotator >=4.0.0
- Removed the HRD and MSI purity reporting thresholds from the genomic landscape plugin.
- Updated the pregenerated `purple.alternate.json`.
- Fixes to enable the expression helper to install correctly.
- GCGI-1770: Add unit tests for the `snv_indel`, `cnv_purple`, and `fusion` plugins; and for the `expression_helper`

## v0.0.4: 2026-08-05
- Modified genomic landscape plugin to support HRD CHORD output from HMF (cannot currently find the files automatically; must be specified in the config)
- Modified genomic landscape plugin to support MSI PURPLE output from HMF (cannot currently find the files automatically; must be specified in the config)
- Minor plot fixes to HMF HRD plugin
- Updated the Purple plugin to support directory input instead of a ZIP file and to generate a populated purple.alternate.json for potential manual runs.
- Updated the expression plugin to support HMF output and to use TPM instead of FPKM.
- Updated fusion, cnv, and snv_indel plugins to support changes to `djerba.util` in Djerba v1.11.11
- Implement integration test that verifies the compatibility between HMF_Djerba and Djerba.
- Use new RODiC database rebuilt using TPM-based data from TCGA GDC.

## v0.0.3: 2025-12-04
- More name fixes in `setup.py`

## v0.0.2: 2025-12-04
- Fix plugin names in `setup.py`
- Add a changelog

## v0.0.1: 2025-12-02
- Initial development release
