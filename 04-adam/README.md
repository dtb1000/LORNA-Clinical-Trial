# Stage 6: ADaM datasets

This folder holds the SAS programs that derive the analysis datasets from the SDTM domains in [`03-sdtm/`](../03-sdtm/), and the 8 datasets they produce. The datasets follow **ADaM v2.1**, the **ADaM Implementation Guide (ADaMIG) v1.3** and the **ADaM Occurrence Data Structure (OCCDS) v1.1**. Every derivation comes from the statistical analysis plan in Section 8 of the [protocol](../docs/LORNA-Trial-Protocol-v1.1.pdf).

## Contents

| Folder | Content | Status |
|---|---|---|
| [`programs/`](programs/) | 10 SAS programs, numbered in run order | Complete |
| [`datasets/csv/`](datasets/csv/) | 8 ADaM datasets as CSV | Complete |
| [`datasets/xpt/`](datasets/xpt/) | 8 ADaM datasets as SAS transport version 5 files | Complete |
| [`define/`](define/) | define.xml (Define-XML v2.1), its stylesheet, spec, Analysis Data Reviewer's Guide and protocol copy | Complete |
| [`validation/`](validation/) | Pinnacle 21 Community validation report | Complete: 5 messages, none blocking |

The [Analysis Data Reviewer's Guide](define/ADRG.pdf) (ADRG) explains every derivation and validation message in detail.

---

## Programs

| Program | Purpose | Reads | Creates |
|---|---|---|---|
| `00_libname.sas` | Defines the SAS libraries | - | `SDTM`, `FINAL`, `XPT`, `CSV` |
| `01_adsl.sas` | Subject-level dataset: populations, treatment, dates, comorbidity flags | `SDTM.DM`, `EX`, `DS`, `DV`, `MH` | `FINAL.ADSL` |
| `02_admh.sas` | Medical history, with first-occurrence flags | `FINAL.ADSL`, `SDTM.MH` | `FINAL.ADMH` |
| `03_addv.sas` | Protocol deviations, with the first important deviation flagged | `FINAL.ADSL`, `SDTM.DV` | `FINAL.ADDV` |
| `04_adcm.sas` | Concomitant medications, with prior and on-treatment flags | `FINAL.ADSL`, `SDTM.CM` | `FINAL.ADCM` |
| `05_adae.sas` | Adverse events: treatment emergence, severity, causality groups, occurrence flags | `FINAL.ADSL`, `SDTM.AE` | `FINAL.ADAE` |
| `06_adex.sas` | Exposure parameters: doses, cumulative dose, duration, compliance | `FINAL.ADSL`, `SDTM.EX` | `FINAL.ADEX` |
| `07_adlb.sas` | Laboratory BDS: analysis visits, baseline, change from baseline, ANL01FL, analysis criteria | `FINAL.ADSL`, `SDTM.LB` | `FINAL.ADLB` |
| `08_advs.sas` | Vital signs BDS: analysis visits, baseline, change from baseline, ANL01FL | `FINAL.ADSL`, `SDTM.VS` | `FINAL.ADVS` |
| `09_export.sas` | Adds the dataset labels and exports every dataset in `FINAL` | `FINAL` | CSV and XPT files |

Run the programs in numerical order. ADSL must come first, because every other dataset takes its population flags, treatment variables and reference dates from `FINAL.ADSL`, and the export must come last.

### Running the programs

1. Create a folder for each library in `00_libname.sas` and change the four paths to your own.
2. Point the `SDTM` library at the folder that holds the SDTM SAS datasets (the `FINAL` library of [`03-sdtm/`](../03-sdtm/)).
3. Run `00_libname.sas`.
4. Run `01_adsl.sas` to `08_advs.sas` in order.
5. Run `09_export.sas`.

---

## Datasets

| Class | Dataset | Records | Subjects | One record per |
|---|---|---|---|---|
| Subject level | ADSL | 300 | 300 | Subject |
| OCCDS | ADMH | 100 | 82 | Medical history condition |
| OCCDS | ADDV | 50 | 45 | Protocol deviation |
| OCCDS | ADCM | 100 | 82 | Medication record |
| OCCDS | ADAE | 83 | 72 | Adverse event |
| BDS | ADEX | 1,200 | 300 | Subject per parameter |
| BDS | ADLB | 7,000 | 300 | Subject per parameter per analysis visit per date |
| BDS | ADVS | 10,500 | 300 | Subject per parameter per analysis visit per date |

Every dataset other than ADSL carries the same ADSL core variables: STUDYID, USUBJID, SITEID, AGEGR1, SEX, TRT01P, TRT01A, TRTSDT, TRTEDT and the four population flags.

### Analysis populations

| Population | Flag | Definition | Drug A | Drug B | Placebo | Total |
|---|---|---|---|---|---|---|
| Intent-to-treat | ITTFL | All randomised | 86 | 110 | 104 | 300 |
| Full analysis set | FASFL | Randomised and dosed, analysed as randomised | 86 | 110 | 104 | 300 |
| Safety | SAFFL | Dosed, analysed as treated | 86 | 110 | 104 | 300 |
| Per-protocol | PPROTFL | Full analysis set, all 4 doses and no important deviation | 76 | 95 | 95 | 266 |

The 34 subjects outside the per-protocol population all received fewer than 4 doses; 12 of them also missed their Week 12 visit, an important deviation.

### Parameters

| Dataset | PARAMCD |
|---|---|
| ADEX | NDOSE, CUMDOSE, EXPDUR, COMPL |
| ADLB | ALT, AST, CRP (chemistry), HGB (haematology) |
| ADVS | SYSBP, DIABP, HR, RESP, TEMP, WEIGHT |

---

## Key derivations from the SAP

| Concept | Definition |
|---|---|
| Populations | See the table above. Flags are derived once in ADSL and copied to every other dataset |
| Baseline (ABLFL) | Last non-missing value on or before the first dose: normally the Day 1 pre-dose value, otherwise Screening (86 baseline records in ADLB and 154 in ADVS come from Screening) |
| Study day | Date minus first dose, plus 1 on or after the first dose, so there is no Day 0 |
| Change from baseline | CHG = value minus baseline, rounded to 1 decimal place; PCHG = 100 × CHG ÷ baseline, rounded to 2 decimal places; post-baseline records only |
| Analysis visits | Laboratory and vital sign results assigned by study day: Screening (before Day 1), Baseline (Day 1), Week 4 (days 2–43), Week 8 (44–71), Week 12 (72–99), Week 16 (100–141) |
| Analysis flag (ANL01FL) | The baseline record plus the record with a value in each post-baseline window. Every subject has at most one record per window, so the SAP rule for choosing between records never applies |
| Treatment-emergent AE (TRTEMFL) | Onset on or after the first dose and no later than 28 days after the last dose, or a missing start date. 80 of the 83 AEs are treatment-emergent |
| AE occurrence flags | AOCCFL, AOCCSFL, AOCCPFL and AOCCIFL mark the first TEAE per subject, per SOC, per preferred term, and of the highest severity |
| Prior and concomitant medication | Every medication is ongoing background therapy with no dates, so all 100 records are both prior (PREFL) and on treatment (ONTRTFL) |
| Exposure | Duration = last dose − first dose + 28 days; compliance = doses received ÷ 4 × 100 |
| Laboratory safety criteria | CRIT1: ALT or AST above 3 × ULN. CRIT2: HGB decrease of at least 2.0 g/dL. Evaluated on every post-baseline record |
| Responders at Week 12 (CRIT3) | CRP: at least 50% reduction. ALT and AST: at or below ULN, among subjects above it at baseline. HGB: increase of at least 1.0 g/dL, among subjects below LLN at baseline. Subjects without a Week 12 value count as non-responders in the analysis |

Traceability to SDTM is kept through the --SEQ variable in every record-level dataset (ADAE, ADCM, ADDV, ADMH, ADLB, ADVS), and through the source and derivation of each variable in define.xml.
