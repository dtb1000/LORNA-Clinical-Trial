# ADaM validation

This folder holds the **Pinnacle 21 Community** validation report for the 8 ADaM datasets and their define.xml.

| File | Content |
|---|---|
| [`LORNA-ADaM-P21-report.xlsx`](LORNA-ADaM-P21-report.xlsx) | Full Pinnacle 21 report from the final run: validation summary, dataset summary, issue summary, record-level details and the rules applied |

## Run settings

| Setting | Value |
|---|---|
| Tool | Pinnacle 21 Community 4.2.0 |
| Engine | FDA (2508.1) |
| Configuration | ADaM-IG 1.3 (FDA) |
| Source data | The 8 XPT files in [`../datasets/xpt/`](../datasets/xpt/), SAS transport version 5 |
| Define.xml | [`../define/define.xml`](../define/define.xml) |
| ADaM CT | 2026-03-27 |
| SDTM CT | 2026-03-27 |
| MedDRA | Not installed, so MedDRA coding was not checked |
| Run date | 8 December 2026 |

## Results

| Run | Datasets | Records | Rejects | Issue summary lines | define.xml mismatches |
|---|---|---|---|---|---|
| First | 8 | 19,333 | 0 | 11 | 4 |
| Final | 8 | 19,333 | 0 | 5 | 0 |

FDA engine 2508.1 marks only rejection criteria with a severity; every message in this report has a blank severity.

## Fixes made after the first run

| Finding (first run) | Fix | Where |
|---|---|---|
| SD0054, SD0060 HLIPFL in define.xml but HLIFL in the dataset (ADSL) | Variable renamed to HLIPFL, as in the spec | `01_adsl.sas` |
| AD0018, SD1324 AVISITN has no label (ADLB, ADVS) | Typo in the LABEL statement corrected, so AVISITN = "Analysis Visit (N)" | `07_adlb.sas`, `08_advs.sas` |
| AD0225 PCHG calculation (ADLB 268, ADVS 97) | Not an error: PCHG is rounded to 2 decimal places. The PCHG method in the spec now states the rounding | Spec, Methods tab |

Two further corrections were made while writing the ADRG, before the final run:

| Issue | Fix | Where |
|---|---|---|
| AOCCIFL was set on non-treatment-emergent AEs for two subjects, unlike the other occurrence flags | AOCCIFL restricted to TEAEs (70 records) | `05_adae.sas` |
| The protocol link in define.xml did not match the file name | Href corrected to `LORNA-Trial-Protocol-v1.1.pdf` | Spec, Documents tab |

## Remaining messages

Each remaining message is explained in Section 6.2 of the [ADRG](../define/ADRG.pdf).

| ID | Dataset | Message | Count | Explanation |
|---|---|---|---|---|
| AD0225 | ADLB | PCHG != (AVAL - BASE)/BASE * 100 | 268 | PCHG is rounded to 2 decimal places. Every flagged record differs from the unrounded value by at most 0.005 (ADRG Appendix II) |
| AD0225 | ADVS | PCHG != (AVAL - BASE)/BASE * 100 | 97 | As for ADLB |
| AD1024 | GLOBAL | Traceability rules not executed due to missing DM dataset | 1 | The SDTM datasets were validated in their own run ([`03-sdtm/validation/`](../../03-sdtm/validation/)), so the ADaM-to-SDTM traceability checks were not executed |
| AD1025 | GLOBAL | Traceability rules not executed due to missing AE dataset | 1 | As for AD1024 |
| AD1026 | GLOBAL | Traceability rules not executed due to missing EX dataset | 1 | As for AD1024 |

## Re-running the validation

1. In Pinnacle 21 Community, open **Validator** and choose Standard *ADaM*, Source Format *SAS Transport (XPORT)* and Configuration *ADaM-IG 1.3 (FDA)*.
2. Add the 8 XPT files from `../datasets/xpt/` and `../define/define.xml`.
3. Set ADaM CT and SDTM CT to *2026-03-27* and select **Validate**.
4. Copy the report from `Documents\Pinnacle 21 Community\reports` into this folder as `LORNA-ADaM-P21-report.xlsx`.
