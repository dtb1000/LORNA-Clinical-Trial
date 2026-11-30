# Stage 1: Data generation

The Python script [`random_CT_data_generator_v4.py`](random_CT_data_generator_v4.py) simulates the LORNA trial and writes the raw data as 26 CSV files:

- the **10 files** used for the SDTM work so far, which are in [`02-raw-data/`](../02-raw-data/) unchanged. Version 4 reproduces them exactly;
- **16 files added in version 4**, so that every SDTM domain the protocol supports can be populated.

The new files are named after the form, log or vendor transfer they come from, not after a domain. As with `visits.csv`, which feeds SE, EX, DM, LB and VS, most of them feed several domains, and several domains draw on more than one file.

## Files

| File | Content |
|---|---|
| [`random_CT_data_generator_v4.py`](random_CT_data_generator_v4.py) | The generator |
| [`tutorial.md`](tutorial.md) | How to run the generator, how each step works, and which settings to change |
| [`data_dictionary.md`](data_dictionary.md) | Every variable in every raw file |

## Running the generator

Requirements: Python 3 and pandas (`pip install pandas`).

```
python random_CT_data_generator_v4.py
```

The script asks for two inputs:

1. **A seed.** The same seed reproduces the same study.
2. **A data quality setting:** CLEAN, MODERATE or SEVERE. This sets the proportion of missing values (0%, 5% or 10%) and, in the version 4 files only, the proportion of data entry errors (0%, 5% or 10%).

The files are written to a `raw_data/` folder in the folder the script is run from.

The data in this repository were generated with **seed 1345** at **SEVERE** quality. Running version 4 with the same inputs gives the 10 files in `02-raw-data/` exactly (`ae.csv` is stored there as `adverse.csv`), plus the 16 new files.

## Output files and the SDTM domains they feed

Record counts are for seed 1345 at SEVERE quality.

### Files produced since version 3

| File | Records | Feeds |
|---|---|---|
| `subjects.csv` | 300 | DM |
| `exposure.csv` | 300 | DM, EX, SE |
| `visits.csv` | 1,750 | SE, EX, DM, LB, VS, SV |
| `deviations.csv` | 50 | DV |
| `labs.csv` | 7,000 | LB |
| `vitals.csv` | 10,500 | VS |
| `ae.csv` | 83 | AE |
| `medical_history.csv` | 100 | MH |
| `concom_med.csv` | 100 | CM |
| `study_metadata.csv` | 1 | Study-level details and the seed |

### Files added in version 4

| File | Records | Content | Feeds |
|---|---|---|---|
| `screening_log.csv` | 353 | Everyone screened: consent, eligibility date, outcome; demographics of the 53 screen failures | DM (screen failures, RFICDTC), DS (informed consent, screen failure) |
| `eligibility_checklist.csv` | 7,766 | All 22 criteria for everyone screened, with the criterion text and comments | IE (criteria not met), TI, CO |
| `iwrs_transactions.csv` | 1,464 | IWRS vendor transfer: randomisation numbers and kit assignments | DS (randomisation), SUPPDM (randomisation number), EC |
| `drug_administration.csv` | 1,200 | Site dosing log: every scheduled dose, given or not, with kit numbers and tablet counts | EC, DA, CO |
| `hepatology_history.csv` | 300 | Cause, diagnosis, biopsy, elastography, cirrhosis and Child-Pugh score | MH (primary diagnosis), PR (liver biopsy), MI (fibrosis and steatosis), FA (liver stiffness), RS (Child-Pugh) |
| `social_history.csv` | 300 | Tobacco, alcohol, caffeine, recreational drugs, education, employment | SU, SC |
| `reproductive_status.csv` | 620 | Childbearing potential, menopause, contraception and urine pregnancy tests of female participants | RP, LB (urine pregnancy test), CM (hormonal contraception) |
| `physical_exam.csv` | 4,730 | Full examination at Screening and brief one at Follow-up, plus height | PE, VS (height) |
| `ecg_tracings.csv` | 4,116 | 12-lead ECGs at Screening and Week 12 | EG |
| `lab_abnormality_review.csv` | 150 | Investigator review of every reported out-of-range result in `labs.csv` | SUPPLB (clinical significance) |
| `lab_vendor_transfer.csv` | 3,630 | Central laboratory results not in `labs.csv`: screening chemistry, haematology, coagulation, hepatitis serology and virology, serum pregnancy tests, unscheduled repeat tests, and screen failures' results | LB, MB (HBsAg, HCV RNA, HCV genotype), IS (HCV antibody), OI (HCV genotype), SV (unscheduled visits) |
| `sample_tracking.csv` | 4,367 | Every blood tube: collection, shipment, receipt, volume and condition | BE, BS, RELSPEC, LB (accession number, specimen condition) |
| `safety_event_details.csv` | 83 | AE number, relationship, action taken, treatment, outcome, special interest, ER visits and SAE criteria for each event in `ae.csv` | AE, SUPPAE, CM (treatments), HO, RELREC |
| `liver_symptom_log.csv` | 71 | Expected liver disease events recorded instead of adverse events (protocol section 7.3.5) | CE, FA (ascites grade), CM |
| `monitoring_findings.csv` | 46 | Deviations other than missed visits, found by the site monitor | DV |
| `study_exit.csv` | 300 | End-of-study form: completion, last dose, vital status | DS (completion), SS |

Trial design domains (TA, TE, TV, TS) and SE are still derived from the protocol and the other domains. TI can now be built from the criterion text in `eligibility_checklist.csv`. RELREC links, for example, an adverse event to the medication that treated it (AE number), and a deviation to the late shipment it describes (accession number).

### Domains not generated

| Domain | Why not |
|---|---|
| DD (Death Details) | No subject dies. Every subject in the reference data completes the study, and adding deaths would change the original 10 files |
| PC, PP (Pharmacokinetics) | Protocol section 7.2: no pharmacokinetic sampling |
| QS, FT (Questionnaires, Functional Tests) | Protocol section 7.2: no patient-reported outcome questionnaires |
| GF, CP (Genomics, Cell Phenotype) | Protocol section 7.2: no genomic testing or specialised assays |
| TU, TR, TD (Tumours and Disease Assessments) | No imaging-based disease assessments. RS holds only the Child-Pugh classification |
| CV, MK, NV, OE, RE and other body-system findings | Not collected; the physical examination covers the body systems |
| MS (Microbiology Susceptibility) | No susceptibility testing |
| AG, ML, SM, TM, RELSUB | Not applicable: no procedure agents, meal data, disease milestones or related subjects |

ECGs, the physical examination, pregnancy tests and substance use go beyond the current protocol and eCRF. Both would need amending to include them.

## What the generator simulates

| Area | How it is simulated |
|---|---|
| Subjects | 300 subjects at 4 sites, enrolled from January 2023, each assigned at random to Drug A, Drug B or placebo |
| Screening | About 15% of people screened fail (53 for 300 randomised), mostly on liver tests, decompensated cirrhosis, infection or anaemia. Their screening results match the reason they failed |
| Medical history | About 30% of subjects have hypertension, type 2 diabetes, hyperlipidemia or a prior stroke, each with a matching background medication |
| Liver disease | Every subject has a cause of chronic liver disease (steatotic, hepatitis C, hepatitis B, alcohol, autoimmune or biliary), a fibrosis stage and, for cirrhosis, a Child-Pugh A score. Hepatitis tests and alcohol history agree with the cause, and liver findings on examination are commoner with cirrhosis |
| Visits | Screening, Baseline, Weeks 4, 8 and 12, and Follow-up; each post-baseline visit has a 5% chance of being missed. Unscheduled visits repeat out-of-range tests |
| Study drug | One tablet per dosing visit, with an IWRS kit number; a missed visit is a dose not given |
| Laboratory tests | ALT, AST, CRP and haemoglobin. Each subject has a personal rate of change; Drug A lowers ALT, AST and CRP most, Drug B less, and placebo barely. Routine chemistry, haematology, coagulation and hepatitis tests at screening |
| Vital signs, ECGs, physical examination | Six vital signs at every visit, with about 10% mildly abnormal and 1% extreme values; ECGs at Screening and Week 12; full and brief physical examinations |
| Adverse events | Each arm has its own events and incidence rates. Drug A has the widest profile, and placebo causes only headache. Each event has a relationship, action, outcome and sometimes a treatment; a severe allergy is treated with prednisone (a prohibited medication) |
| Liver disease events | Pruritus, cramps, discomfort, oedema and, in cirrhosis, ascites, recorded as disease events rather than adverse events |
| Samples | Every tube is tracked from collection to receipt; about 2% arrive haemolysed, lipaemic, clotted or underfilled, and 1.5% of shipments are late |

## Intentional data quality issues

| Issue | Where it appears | How often |
|---|---|---|
| Missing values | Age, sex, race, ethnicity, laboratory and vital sign results; most measurements and answers in the version 4 files | Set by the quality setting |
| Data entry errors | Version 4 files: Yes/No answers as Y, yes, YES and so on; inconsistent capitalisation; dates with the wrong year or with day and month swapped; kit numbers with two digits swapped | Set by the quality setting |
| Invalid ages (-5, 150 or 999) | `subjects.csv` | About 1% of subjects |
| Inconsistent coding | Sex, race and ethnicity, for example "Male", "male" and "Man" | Every quality setting |
| Missed visits | `deviations.csv`, with no visit, laboratory or vital sign records | About 5% of each post-baseline visit |
| Out-of-range laboratory values | `labs.csv`, `lab_vendor_transfer.csv` | Arise naturally from the simulated values |
| Abnormal and implausible vital signs | `vitals.csv`, for example a systolic blood pressure of 300 mmHg | About 10% abnormal, 1% extreme |
| Partial dates | Diagnosis, biopsy, contraception and tobacco and alcohol dates, in the eCRF's DD-MMM-YYYY form with UN and UNK | Every quality setting |
| Laboratory codes that are not CDISC codes | `lab_vendor_transfer.csv`, for example TBIL, ALKP, CREA and PLT | Every quality setting |

The missing values and data entry errors depend on the quality setting; the other issues appear at every setting, including CLEAN. Running the same seed at different settings gives the same subjects, visits, events and results. Only the missing values and entry errors differ, and the investigator reviews and repeats only results that were reported, so `lab_abnormality_review.csv` and the unscheduled visits vary slightly.

## Changes from version 3

- 16 new files, listed above.
- `QUALITY_SETTINGS` `error_rate` is now used, for data entry errors in the new files.
- A subject's conditions are written in a fixed order (`CONDITION_ORDER`), so medical history and medications are reproducible. This order reproduces the reference files.
- The CSV files are written once, after all subjects are generated, instead of after every subject. The content is unchanged.
