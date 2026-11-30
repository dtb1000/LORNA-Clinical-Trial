# Synthetic Clinical Trial Data Generator

## Overview
This project generates realistic synthetic clinical trial datasets for use in clinical programming, data management, SDTM mapping and SAS programming projects. The generator simulates a complete Phase II, parallel-group clinical trial and produces multiple related datasets that mimic those collected during an actual study.

Version 4 adds 16 files to the 10 produced by version 3, so that every SDTM domain the LORNA protocol supports can be populated. The new files look like the exports a study team receives: eCRF forms, site logs and vendor transfers. Their names describe where the data come from, not which domain they belong to, and most of them feed more than one domain.

## Features
The generator creates data for:
- Study metadata
- Screening, including screen failures, and the eligibility checklist
- Subject demographics
- Randomisation and kit assignment (IWRS)
- Study drug administration and treatment exposure
- Medical history and chronic liver disease history
- Social history and reproductive status
- Concomitant medications
- Study visits, including unscheduled visits
- Protocol deviations
- Laboratory results, the central laboratory transfer and sample tracking
- Vital signs, physical examinations and ECGs
- Adverse events and their follow-up details
- Liver disease events
- End of study

It also includes:
- Random treatment allocation
- Longitudinal laboratory trends
- A fixed visit schedule
- Missing values
- Data entry errors
- Random protocol deviations
- Subject-specific treatment responses
- Data that agree across files (for example, hepatitis results that match the cause of liver disease)
- Reproducible random number generation using a user-defined seed

## Requirements
- Python 3
- pandas (`pip install pandas`)

All other modules used (`pathlib`, `datetime`, `random`) are part of the Python standard library.

## Running the generator
Run the script from PyCharm, or from a terminal:

```
python random_CT_data_generator_v4.py
```

The script asks for two inputs.

**Input a random number between 1 and 10000:**

Using the same seed reproduces exactly the same clinical trial, and different seeds generate different studies. The seed is read as text and is not checked, so any text works, and "42" and "042" count as different seeds. The seed is saved in `study_metadata.csv`.

**Input the desired quality of output data:**

Type CLEAN, MODERATE or SEVERE exactly as shown, in capitals. Any other value stops the script with an error. The setting decides two rates in `QUALITY_SETTINGS`:

| Setting | Missing values (`missing_rate`) | Data entry errors in the version 4 files (`error_rate`) |
|---|---|---|
| CLEAN | 0% | 0% |
| MODERATE | 5% | 5% |
| SEVERE | 10% | 10% |

The other data quality issues (invalid ages, inconsistent coding, missed visits, abnormal vital signs, partial dates and laboratory codes) appear at the same rates at every setting, including CLEAN. Running the same seed with different settings gives the same subjects, treatments, visits, events and results; only the missing values and entry errors differ. Because the investigator reviews only results that were reported, the number of reviewed results and unscheduled repeat tests also varies slightly.

After execution, a folder called `raw_data` is created in the folder the script is run from. Existing files in it are overwritten. It contains 26 CSV files.

The 10 files produced since version 3:
1. `ae.csv`: adverse events
2. `concom_med.csv`: concomitant medications taken by subjects
3. `deviations.csv`: protocol deviations (missed visits)
4. `exposure.csv`: treatment arm and treatment start and end dates
5. `labs.csv`: laboratory test results for each subject at each visit
6. `medical_history.csv`: subjects' underlying conditions
7. `study_metadata.csv`: study details, including the seed used
8. `subjects.csv`: subject demographics and enrolment dates
9. `visits.csv`: each subject's attended visits
10. `vitals.csv`: vital signs measurements for each subject at each visit

The 16 files added in version 4:

11. `drug_administration.csv`: the site's dosing log, with kit numbers
12. `ecg_tracings.csv`: 12-lead ECGs at Screening and Week 12
13. `eligibility_checklist.csv`: every inclusion and exclusion criterion for everyone screened
14. `hepatology_history.csv`: chronic liver disease history
15. `iwrs_transactions.csv`: randomisation numbers and kit assignments from the IWRS vendor
16. `lab_abnormality_review.csv`: the investigator's review of out-of-range results
17. `lab_vendor_transfer.csv`: extra central laboratory results
18. `liver_symptom_log.csv`: liver disease events recorded instead of adverse events
19. `monitoring_findings.csv`: deviations found by the site monitor
20. `physical_exam.csv`: physical examinations and height
21. `reproductive_status.csv`: childbearing potential, contraception and urine pregnancy tests
22. `safety_event_details.csv`: follow-up details for each adverse event
23. `sample_tracking.csv`: every blood tube collected, shipped and received
24. `screening_log.csv`: everyone screened, including screen failures
25. `social_history.csv`: tobacco, alcohol, caffeine, drugs, education and employment
26. `study_exit.csv`: the end-of-study form

[`data_dictionary.md`](data_dictionary.md) describes every variable, and [`README.md`](README.md) shows which SDTM domains each file feeds.

## How the generator works

The script runs in two phases.

- **Phase 1** (Steps 1 to 7) is the version 3 generator. It uses the random numbers in the same order as version 3, so the same seed gives the same 10 files. While it runs, it keeps what it knows about each subject (true age and sex, treatment, visits attended and missed, laboratory values, adverse events) in an internal list, `subject_context`.
- **Phase 2** (Steps 8 to 16) creates the version 4 files from that list. It starts only after Phase 1 has finished, so it can never change the version 3 files.

### Step 1: Study setup
Before generating any subjects, the script defines the study configuration (`STUDY_CONFIG`), treatment arms (`ARMS`), sites (`SITES`), visit schedule (`VISITS`), demographic values, medical history and medication dictionaries (`MED_HIST`, `CON_MED`), laboratory tests (`LABS`), vital signs (`VS`), treatment effects (`TREATMENT_EFFECTS`) and adverse event profiles (`AE_PROFILE`). The settings for the version 4 data follow, under the heading "Settings for the data added in version 4".

### Step 2: Create subjects
Each subject is assigned the following attributes:
- Subject number and subject ID (SUBJ001 to SUBJ300)
- Site ID, chosen at random
- Age, between 18 and 85
- Sex
- Race
- Ethnicity
- Enrolment date: 1 January 2023 plus the subject number plus 0 to 2 days
- Treatment arm, chosen at random with equal probability

Sex, race and ethnicity are chosen from lists that deliberately mix spellings and capitalisation. Demographic values may be missing, depending on the quality setting, and about 1% of ages are replaced with an invalid value (-5, 150 or 999). The version 4 data use the true age and sex, so a subject whose sex is missing in `subjects.csv` can still have records in `reproductive_status.csv`.

Treatment starts on the enrolment date and ends 84 days later (Week 12). Both dates are recorded in `exposure.csv`.

### Step 3: Medical history
Approximately 30% of subjects have one or more medical conditions. Each condition has its own prevalence and generates a matching concomitant medication:

| Condition | Prevalence | Medication |
|---|---|---|
| Hypertension | 40% | Lisinopril |
| Type 2 Diabetes | 20% | Metformin |
| Hyperlipidemia | 25% | Simvastatin |
| Stroke | 5% | Losartan |

The dose, formulation and frequency of each medication are chosen using the weights in `CON_MED`. A subject's conditions are written in the order set by `CONDITION_ORDER`. No dates are recorded for conditions or medications.

### Step 4: Visits
Each subject follows the visit schedule below. Days are counted from Baseline, which is the enrolment date and the first day of treatment.

| Visit | Day |
|---|---|
| SCREENING | -14 |
| BASELINE | 0 |
| WEEK 4 | 28 |
| WEEK 8 | 56 |
| WEEK 12 | 84 |
| FOLLOW-UP | 112 |

Every attended visit falls exactly on its scheduled day. Week 4, Week 8, Week 12 and Follow-up each have a 5% chance of being missed. A missed visit is recorded in `deviations.csv` as "Missed visit" with its scheduled date, and no visit, laboratory or vital signs records are created for it. Screening and Baseline are never missed.

### Step 5: Laboratory results
Four tests are generated at every attended visit:

| Test | Reference range | Baseline mean (SD) |
|---|---|---|
| ALT | 7–56 U/L | 40 (8) |
| AST | 8–48 U/L | 35 (6) |
| CRP | 0–10 mg/L | 5 (2) |
| HGB | 12–17.5 g/dL | 14 (1.2) |

The same reference range is used for all subjects. Each subject receives a personal rate of change for each test, drawn from their arm's range and kept for the whole trial. Each result is the subject's baseline value, minus the weeks since Baseline multiplied by that rate, plus random biological variability. Results are rounded to one decimal place and never fall below a set minimum.

- Drug A generally produces the greatest decrease in ALT, AST and CRP.
- Drug B produces a smaller decrease.
- The placebo produces little or no decrease.
- HGB stays roughly stable in all arms.

Screening also counts as week 0, so Screening and Baseline results differ only by random variability. The decrease continues to the Follow-up visit (Week 16), after treatment has ended. Some results may be missing, depending on the quality setting.

### Step 6: Vital signs
Vital signs are generated independently at every visit, so a subject's values are not linked from one visit to the next; weight, for example, can change by tens of kilograms between visits. About 1% of values are extreme outliers, about 10% are mildly abnormal, and the rest are normal. All values are rounded to whole numbers, including temperature. The parameters monitored are:
- Systolic blood pressure (mmHg)
- Diastolic blood pressure (mmHg)
- Heart rate (bpm)
- Respiratory rate (breaths/min)
- Temperature (C)
- Weight (kg)

Some results may be missing, depending on the quality setting.

### Step 7: Adverse events
Each treatment arm has its own safety profile:

| Arm | Possible events (incidence) |
|---|---|
| Drug A | Headache (18%), Dizziness (10%), Fatigue (15%), Nausea (12%), Allergy (3%) |
| Drug B | Headache (9%), Fatigue (7%), Nausea (5%) |
| Placebo | Headache (10%) |

Each event occurs at most once per subject. For every event that occurs, the script determines:
- Severity (MILD, MODERATE or SEVERE), using the arm's weights
- Seriousness (YES or NO)
- The visit at which it is reported, chosen at random from Baseline to Week 12
- Start date: 0 to 3 days after that visit's scheduled date
- End date: 0 to 2 days after the start date

The visit is chosen independently of missed visits, so an adverse event can be linked to a visit that was missed. The relationship to study drug, the action taken, the treatment and the outcome are added in Step 14.

### Step 8: Screening and eligibility
The number of screen failures is set by `SCREEN_FAIL_RATE` (15% of everyone screened, so 53 for 300 randomised subjects). Each screen failure gets a screening date within the enrolment period, a site, demographics from the same mixed lists as Step 2, and a reason for failing chosen with the weights in `SCREEN_FAIL_REASONS`. One in ten also fails a second criterion. Screen failures are numbered after the randomised subjects (SUBJ301 onwards).

The reason decides the rest of the record: an ALT/AST failure has ALT 3 to 5 times the upper limit, a pregnancy failure is a woman with a positive serum pregnancy test, an age failure is 86 to 90 years old, and so on. The investigator's comment (`FAIL_COMMENTS`) quotes the values.

`screening_log.csv` lists everyone screened. Consent is obtained on the screening date. Randomised subjects are assessed as eligible 1 to 7 days before Baseline. Their demographics stay in `subjects.csv`, so only screen failures have demographics in the log. `eligibility_checklist.csv` has all 22 criteria from the eCRF for everyone screened: randomised subjects meet every criterion, and each screen failure fails at least one.

### Step 9: Randomisation and study drug
Subjects receive randomisation numbers (R0001 onwards) in the order they were randomised. Every dose given has a unique six-digit kit number. `iwrs_transactions.csv` holds the vendor's record: one randomisation and one kit assignment per dose given. `drug_administration.csv` holds the site's record: all four scheduled doses, with a dose at a missed visit recorded as "Not given". The site copies the kit number from the kit label, so at the MODERATE and SEVERE settings some kit numbers have two digits swapped and no longer match the IWRS.

### Step 10: Liver disease history, social history and reproductive status
Each randomised subject receives:
- A cause of liver disease (`CLD_AETIOLOGIES`), a diagnosis 1 to 15 years before screening (`DIAGNOSIS_METHODS`), a fibrosis stage (`FIBROSIS_STAGES`) and, usually, a recent elastography result that matches the stage (`STIFFNESS_BY_STAGE`). Stage F4 is cirrhosis.
- Screening chemistry, haematology and coagulation results. With cirrhosis, bilirubin, albumin, INR and platelets are worse, but stay within Child-Pugh class A, and the Child-Pugh score is calculated from them.
- Hepatitis tests that match the cause: HBsAg is positive in hepatitis B; the HCV antibody is reactive in hepatitis C (and in 2% of others, from a past infection). HCV RNA is tested only after a reactive antibody, and the genotype only when RNA is detected.
- A social history. Subjects with alcohol-associated liver disease are former drinkers, and most subjects aged 67 or over are retired.
- For female participants, childbearing potential depends on age: most under 50 are of childbearing potential, few aged 50 to 55, none older. Participants of childbearing potential record a contraception method, have a serum pregnancy test at screening and a urine pregnancy test before every dose. All tests are negative.

Historical dates are written as the eCRF asks for them (DD-MMM-YYYY, with UN and UNK for unknown parts), and many are partial.

### Step 11: Physical examination and ECG
At screening, the physical examination records height (from a sex-specific distribution) and 10 body systems. Each body system has its own chance of an abnormal finding (`PE_SYSTEMS`), doubled for the abdomen in cirrhosis. At follow-up, a brief examination of five body systems finds 80% of the screening abnormalities again.

ECGs are taken at Screening and Week 12. Heart rate, PR, QRS and QTcF are drawn at random; RR is calculated from heart rate, and QT from QTcF with Fridericia's formula. The interpretation agrees with the measurements: a heart rate below 55 is sinus bradycardia and a PR interval above 200 msec is first-degree AV block. About 10% of the others have another non-significant finding.

### Step 12: Laboratory review and unscheduled visits
Every result in `labs.csv` outside its reference range is reviewed by the investigator, unless it is missing. About 8% are judged clinically significant (`CLIN_SIG_RATE`). A repeat test is required for those and for 30% of the others (`REPEAT_RATE`). A repeat happens at an unscheduled visit 3 to 10 days later, but only if that falls before the subject's next visit. Its result follows the subject's treatment trend, like any other result.

### Step 13: Laboratory transfer and sample tracking
Every blood collection (scheduled, unscheduled and screen failure) gets an accession number, a collection time and its tubes: a serum tube and an EDTA tube at every visit, plus a citrate tube and a serology tube at screening. `lab_vendor_transfer.csv` holds the results from Steps 8, 10 and 12, flagged H, L or A, and explains any missing result. If a tube arrived haemolysed or underfilled, the comment says so. The laboratory uses its own test codes (TBIL, ALKP, CREA, PLT and so on). `sample_tracking.csv` records each tube's volume, shipment and receipt. About 1.5% of shipments are 3 to 6 days late.

### Step 14: Adverse event details and liver disease events
For each adverse event in `ae.csv`, `safety_event_details.csv` adds:
- An AE number, counting the subject's events in order of start date
- The relationship to study drug, using `AE_RELATIONSHIP`: mostly related for Drug A and Drug B, mostly unrelated for placebo
- The action taken: "Not applicable" if the event started on or after the last dose, otherwise "Dose not changed"
- A treatment, using `AE_TREATMENTS`, for example acetaminophen for headache. A severe allergy is treated with prednisone, which the protocol prohibits, and 70% of severe allergies lead to an emergency room visit
- The outcome, whether the event is of special interest (allergic reactions), and, for serious events, the SAE criteria and hospital dates

`liver_symptom_log.csv` records the liver disease events in `LIVER_EVENTS` between the first dose and the last contact. Ascites occurs only in cirrhosis, and pruritus is commoner in primary biliary cholangitis. An event still present at the last contact is ongoing. Some events start a medication.

### Step 15: Monitoring findings
The site monitor records deviations other than missed visits:
- consent signed on a superseded form (1% of subjects)
- study drug given before the pre-dose sample (1% of doses)
- each use of prednisone from Step 14
- each late shipment from Step 13

### Step 16: End of study
Every randomised subject completes the study, because the generator has no withdrawals. The completion date is the last contact: the last visit attended, or the end of an adverse event if later. `study_exit.csv` also records the last dose date, whether the follow-up visit was attended, and the vital status (Alive).

### Data entry errors
At the MODERATE and SEVERE settings, these errors are added to the version 4 files at the error rate:
- Yes/No answers entered as Y, yes, YES, N, no or NO
- Some text in other capitalisations, for example "Abnormal" as ABN, or a unit as mg/dl
- Some dates entered with the previous year, or with day and month swapped: consent, dosing, review, liver event, completion and last dose dates
- Kit numbers in `drug_administration.csv` with two neighbouring digits swapped

The version 3 files have no entry errors, so they stay exactly as before.

## Utility functions used in the script
Several helper functions keep the code modular. They can be altered to produce more, less or different data. The functions defined in the script are:

Functions used since version 3:
1. `maybe_missing()`: replaces a value with a missing value at the rate set by the quality setting
2. `weighted_choice()`: performs probability-weighted sampling from a dictionary
3. `maybe_invalid_age()`: replaces about 1% of ages with an impossible value
4. `random_enrolment_date()`: creates enrolment dates
5. `create_baseline_labs()`: generates baseline laboratory values
6. `create_vital_signs()`: generates one normal, mildly abnormal or extreme vital signs value
7. `create_subject_response()`: creates each subject's rate of change for each laboratory test
8. `treatment_effect()`: calculates a laboratory result at a given week
9. `generate_data()`: creates the version 3 records for every subject (Steps 2 to 7)

Helpers added in version 4:

10. `entry_variant()`: replaces a text value with another spelling at the error rate
11. `yes_no()`: writes Yes or No, sometimes as Y, yes, YES and so on
12. `entry_date()`: writes a date, sometimes with the wrong year or with day and month swapped
13. `entry_number()`: copies a number, sometimes with two neighbouring digits swapped
14. `partial_date()`: writes a historical date as DD-MMM-YYYY, with UN and UNK for unknown parts
15. `random_time()`: creates a clock time
16. `unique_number()`: creates a random number not used before (kit and accession numbers)
17. `subject_keys()`: returns the SUBJECT_NUM, SUBJECT_ID and SITE_ID columns
18. `last_contact_date()`: returns a subject's last visit, or the end of their last adverse event if later
19. `dose_dates()`: returns the dates of the doses a subject received
20. `create_screening_chemistry()`: generates the screening chemistry, haematology and coagulation results
21. `child_pugh_score()`: calculates the Child-Pugh score
22. `create_virology()`: generates hepatitis B and C results that match the cause of liver disease
23. `lab_vendor_row()`: creates one row of the laboratory transfer

Functions that create the version 4 files, in the order they run:

24. `generate_screening()`: Step 8
25. `generate_dosing()`: Step 9
26. `generate_hepatology_history()`, `generate_social_history()`, `generate_reproductive_status()`: Step 10
27. `generate_physical_exam()`, `generate_ecg()`: Step 11
28. `generate_lab_review()`: Step 12
29. `plan_lab_collections()`, `generate_lab_vendor_transfer()`, `generate_sample_tracking()`: Step 13
30. `generate_safety_event_details()`, `generate_liver_symptom_log()`: Step 14
31. `generate_monitoring_findings()`: Step 15
32. `generate_study_exit()`: Step 16
33. `export_data()`: writes all 26 files

Every version 4 helper draws the same random numbers whatever the quality setting. That is why different settings of one seed contain the same records. If you change a helper, keep the random draws outside any `if` that depends on the quality setting.

## Making changes

| To change | Edit |
|---|---|
| Number of subjects | `N_SUBJECTS` in `STUDY_CONFIG` |
| Number of sites | `range(1, 5)` in `SITES` (`N_SITES` in `STUDY_CONFIG` is not used to create the sites) |
| Missing value and entry error rates | `missing_rate` and `error_rate` in `QUALITY_SETTINGS` |
| Visit schedule | `VISITS`, and `AE_VISITS` for the visits at which adverse events can be reported; `DOSING_VISITS` and `ECG_VISITS` for doses and ECGs |
| Treatment arms | `ARMS`, with a matching entry in `TREATMENT_EFFECTS` and `AE_PROFILE` for each treatment name |
| Laboratory tests | `LABS`, `create_baseline_labs()` and each arm in `TREATMENT_EFFECTS`; `EXTRA_LABS` and `create_screening_chemistry()` for the screening tests |
| Vital signs | `VS` and the three value dictionaries in `create_vital_signs()` |
| Adverse events | The arm's `events` in `AE_PROFILE`; `AE_TREATMENTS` and `AE_RELATIONSHIP` for their details |
| Screen failures | `SCREEN_FAIL_RATE`, `SCREEN_FAIL_REASONS` and `FAIL_COMMENTS` |
| Liver disease | `CLD_AETIOLOGIES`, `DIAGNOSIS_METHODS`, `FIBROSIS_STAGES` and `STIFFNESS_BY_STAGE`; `LIVER_EVENTS` for the disease events |
| Physical examination and ECG | `PE_SYSTEMS`, `BRIEF_PE_SYSTEMS`, `ECG_PARAMETERS` and `ECG_FINDINGS` |
| Laboratory review and samples | `CLIN_SIG_RATE`, `REPEAT_RATE`, `TUBES` and `LATE_SHIPMENT_RATE` |

Changing anything used in Phase 1 (Steps 1 to 7) changes the version 3 files, so they will no longer match the reference copy in `02-raw-data/`. Changing only version 4 settings leaves them unchanged.

## License and disclaimer
The Python script has been made open-source for anyone to use, modify and improve. This project is intended for educational and portfolio purposes. The generated data are entirely synthetic and contain no real patient information.
