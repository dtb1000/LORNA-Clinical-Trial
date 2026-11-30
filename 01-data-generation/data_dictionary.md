## **DATA DICTIONARY**

The generator writes 26 files. The first 10 have been produced since version 3; the 16 marked *(version 4)* were added in version 4. Every subject-level file starts with the same three identifiers (SUBJECT\_NUM, SUBJECT\_ID and SITE\_ID), so the files can be joined on SUBJECT\_ID.

Dates are written as YYYY-MM-DD unless stated otherwise. Historical dates collected as the eCRF asks for them use DD-MMM-YYYY, with UN for an unknown day and UNK for an unknown month (for example 14-AUG-2019, UN-OCT-2008 or UN-UNK-2012). Yes/No fields contain Yes or No, but at the MODERATE and SEVERE settings some answers are entered as Y, yes, YES, N, no or NO.

### **ae.csv** (stored in this repository as adverse.csv)
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. TREATMENT: Treatment arm to which subject is assigned
5. VISIT: Visit during which adverse event was reported
6. REPORTED\_EVENT: Type of adverse event
7. SEVERITY: Severity of reported adverse event
8. SERIOUS: Seriousness of adverse event
9. START\_DATE: Start date of adverse event
10. END\_DATE: End date of adverse event

### **concom\_med.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. MEDICATION: Name of non-study drugs being taken by the subject
5. DOSE: Dose of concomitant medication
6. UNIT: Unit of dose
7. FORMULATION: Formulation of concomitant medication
8. FREQUENCY: Frequency of dose

### **deviations.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. ERROR: Type of deviation
5. VISIT\_TYPE: Type of visit
6. VISIT\_DATE: Date of visit

### **drug\_administration.csv** *(version 4)*
One record per randomised subject per dosing visit (Baseline, Week 4, Week 8 and Week 12), including doses not given. This is the site's administration log (eCRF form 9).
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Dosing visit
5. STATUS: Given or Not given
6. DATE\_GIVEN: Date the tablet was taken; blank if not given. May contain an entry error (wrong year, or day and month swapped)
7. KIT\_NUMBER: Kit number copied by the site from the kit label. May contain a transcription error (two neighbouring digits swapped); compare with iwrs\_transactions.csv
8. TABLETS\_DISPENSED: Number of tablets dispensed (1 if given, 0 if not)
9. TABLETS\_RETURNED: Number of tablets returned (0 if given; blank if not given)
10. REASON\_NOT\_GIVEN: Reason the dose was not given (Missed visit)
11. COMMENT: Free-text comment by the site

### **ecg\_tracings.csv** *(version 4)*
One record per ECG parameter, plus one interpretation record, for each 12-lead ECG. ECGs are recorded at Screening and Week 12 (if attended), supine and before dosing.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Visit
5. ECG\_DATE: Date of the ECG
6. ECG\_TIME: Time of the ECG (HH:MM)
7. POSITION: Position of the subject (Supine)
8. PARAMETER: Heart rate, RR interval, PR interval, QRS duration, QT interval, QTcF interval or Overall interpretation
9. RESULT: Measured value; for the interpretation, Normal or "Abnormal, not clinically significant: " followed by the finding
10. UNIT: Unit of the measurement (beats/min or msec)

### **eligibility\_checklist.csv** *(version 4)*
One record per inclusion and exclusion criterion (9 and 13) for everyone screened, including screen failures (eCRF form 2).
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. ASSESSMENT\_DATE: Date eligibility was assessed
5. CRITERION\_TYPE: Inclusion or Exclusion
6. CRITERION\_NO: Criterion number within its type
7. CRITERION\_TEXT: Wording of the criterion, as on the eCRF
8. RESPONSE: For an inclusion criterion, "Criterion met?"; for an exclusion criterion, "Criterion present?". A subject is eligible when every inclusion answer is Yes and every exclusion answer is No
9. COMMENT: Investigator's comment, given for every criterion that makes the subject ineligible

### **exposure.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. TREATMENT\_ARM: Treatment arm to which subject is assigned
5. ARM\_CODE: Treatment arm code
6. START\_DATE: Date on which treatment was started
7. END\_DATE: Date on which treatment was ended

### **hepatology\_history.csv** *(version 4)*
One record per randomised subject, describing their chronic liver disease (CLD) at screening.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. ASSESSMENT\_DATE: Date of the assessment (the screening date)
5. CLD\_AETIOLOGY: Cause of the liver disease
6. DIAGNOSIS\_DATE: Date the liver disease was diagnosed (DD-MMM-YYYY, partial dates allowed)
7. DIAGNOSIS\_METHOD: How the diagnosis was made: Liver biopsy, Transient elastography, Ultrasound, or Serology and clinical findings
8. BIOPSY\_DATE: Date of the diagnostic liver biopsy (DD-MMM-YYYY, partial dates allowed); blank if no biopsy
9. FIBROSIS\_STAGE: METAVIR fibrosis stage (F0 to F4) reported by the biopsy
10. STEATOSIS\_GRADE: Steatosis grade (S1 to S3) reported by the biopsy, for steatotic and alcohol-associated liver disease
11. ELASTOGRAPHY\_DATE: Date of the most recent transient elastography in the year before screening (DD-MMM-YYYY)
12. LIVER\_STIFFNESS\_KPA: Liver stiffness from that elastography (kPa)
13. CIRRHOSIS: Whether the subject has cirrhosis (Yes or No)
14. CHILD\_PUGH\_SCORE: Child-Pugh score at screening, for subjects with cirrhosis. It agrees with the screening bilirubin, albumin and INR in lab\_vendor\_transfer.csv, with no ascites or encephalopathy
15. CHILD\_PUGH\_CLASS: Child-Pugh class (A) for subjects with cirrhosis

### **iwrs\_transactions.csv** *(version 4)*
Transfer from the interactive web response system (IWRS) vendor: one record per randomisation and per kit assigned. It holds no treatment information, so it stays blinded.
1. TRANSACTION\_ID: Transaction number, in the order the transactions happened
2. SUBJECT\_NUM: Subject serial number
3. SUBJECT\_ID: Unique subject identifier
4. SITE\_ID: Study site identifier
5. TRANSACTION\_TYPE: Randomisation or Kit assignment
6. TRANSACTION\_DATE: Date of the transaction
7. VISIT\_TYPE: Visit at which the transaction took place
8. RAND\_NUMBER: Randomisation number (R0001 onwards, in order of randomisation)
9. KIT\_NUMBER: Six-digit number of the kit assigned (Kit assignment only)

### **lab\_abnormality\_review.csv** *(version 4)*
One record per result in labs.csv outside its reference range, reviewed by the investigator (eCRF form 7). Missing results are not reviewed.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Visit of the out-of-range result
5. VISIT\_DATE: Date of that visit
6. TEST: Test code, as in labs.csv
7. CLIN\_SIGNIFICANT: Whether the investigator judged the result clinically significant
8. REPEAT\_REQUIRED: Whether a repeat test was required. A repeat is done at an unscheduled visit, and its result is in lab\_vendor\_transfer.csv
9. INVESTIGATOR\_INITIALS: Initials of the reviewer
10. REVIEW\_DATE: Date of the review. May contain an entry error

### **lab\_vendor\_transfer.csv** *(version 4)*
Transfer from the central laboratory of the results that are not in labs.csv: the routine chemistry, haematology, coagulation, serology, virology and pregnancy tests at screening; the repeat tests at unscheduled visits; and every screening result for screen failures. Test codes are the laboratory's own, not CDISC codes.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: SCREENING or UNSCHEDULED
5. COLLECTION\_DATE: Date the sample was collected
6. COLLECTION\_TIME: Time the sample was collected (HH:MM)
7. ACCESSION\_NUMBER: Laboratory accession number of the collection; links to sample\_tracking.csv
8. PANEL: CHEMISTRY, HEMATOLOGY, COAGULATION, SEROLOGY, VIROLOGY or PREGNANCY
9. TEST\_CODE: Laboratory test code: ALT, AST, CRP, HGB, TBIL, ALB, ALKP, CREA, PLT, WBC, INR, HBSAG, HCVAB, HCVRNA, HCVGT or HCGS
10. TEST\_NAME: Laboratory test name
11. RESULT: Result. Numeric for quantitative tests; Positive/Negative, Reactive/Non-reactive or a genotype for qualitative tests; HCV RNA is a number (IU/mL) or "Not detected". HCV RNA is tested only after a reactive antibody, and the genotype only when RNA is detected
12. UNIT: Unit as reported. Its capitalisation may vary (for example mg/dL, MG/DL or mg/dl)
13. REF\_LOW: Lower limit of the reference range
14. REF\_HIGH: Upper limit of the reference range
15. FLAG: H (high), L (low) or A (abnormal qualitative result)
16. COMMENT: Laboratory comment explaining a missing result

### **labs.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Type of visit
5. VISIT\_DATE: Date of visit
6. TEST: Test code
7. TEST\_NAME: Full name of test parameter
8. RESULT: Measured value of test parameter
9. UNIT: Unit in which the test parameter is measured
10. LOWER: Normal lower limit of test parameter
11. UPPER: Normal upper limit of test parameter

### **liver\_symptom\_log.csv** *(version 4)*
Events expected in chronic liver disease that the protocol (section 7.3.5) records in the study database without reporting them as adverse events, from the first dose to the last contact.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. EVENT: Pruritus, Muscle cramps, Right upper quadrant discomfort, Peripheral oedema or Ascites
5. START\_DATE: Start date. May contain an entry error
6. END\_DATE: End date; blank if ongoing. May contain an entry error
7. ONGOING: Whether the event was still present at the last contact
8. SEVERITY: Mild or Moderate
9. ASCITES\_GRADE: Grade of ascites (Grade 1 or Grade 2), for ascites only
10. MEDICATION\_STARTED: Whether a medication was started for the event
11. MEDICATION\_NAME: Name of the medication
12. MEDICATION\_DOSE: Dose
13. MEDICATION\_UNIT: Unit of dose
14. MEDICATION\_FORM: Dosage form
15. MEDICATION\_FREQUENCY: Frequency (QD, BID)
16. MEDICATION\_ROUTE: Route

The medication starts on the event's start date and, if the event ends, ends with it.

### **medical\_history.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. MEDICAL\_BG: Underlying condition of the subject

### **monitoring\_findings.csv** *(version 4)*
Protocol deviations other than missed visits, found by the site monitor (eCRF form 11, "Other deviation").
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. DEVIATION\_TYPE: Other deviation
5. VISIT\_TYPE: Visit concerned; blank if the deviation is not tied to a visit
6. DEVIATION\_DATE: Date of the deviation
7. DESCRIPTION: What happened: consent on a superseded form, study drug given before the pre-dose sample, prohibited medication (prednisone for a severe allergic reaction, with the AE number), or samples shipped late (with the accession number)
8. ACTION\_TAKEN: Corrective action
9. IDENTIFIED\_DATE: Date the monitor identified the deviation

### **physical\_exam.csv** *(version 4)*
One record per examination item: a full examination at Screening (height and 10 body systems) and a brief one at Follow-up (5 body systems), if attended.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: SCREENING or FOLLOW-UP
5. EXAM\_DATE: Date of the examination
6. EXAM\_ITEM: Height, or the body system examined
7. RESULT: Height in cm, or Normal/Abnormal for a body system ("Abnormal" may be entered as ABN or abnormal)
8. UNIT: cm for height; blank otherwise
9. FINDING: Description of an abnormal finding
10. CLIN\_SIGNIFICANT: Whether an abnormal finding is clinically significant

### **reproductive\_status.csv** *(version 4)*
One record per question for female participants (sex Female, female, Woman or woman, including those whose sex is missing in subjects.csv). Screening questions are followed by a urine pregnancy test before every dose for participants of childbearing potential.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Visit
5. VISIT\_DATE: Date of the visit
6. ITEM: Childbearing potential, Menopausal status, Reason not of childbearing potential, Contraception method, Contraception start date, Currently breastfeeding or Urine pregnancy test
7. RESPONSE: Answer. Contraception start date uses DD-MMM-YYYY with partial dates allowed. The urine test result "Negative" may be entered as Neg, negative or NEG. Hormonal contraception (combined oral contraceptive, progestogen implant, hormonal intrauterine system) is also a medication

### **safety\_event\_details.csv** *(version 4)*
One record per adverse event in ae.csv, with the eCRF fields that ae.csv does not have (eCRF form 10). Join to ae.csv on SUBJECT\_ID, REPORTED\_EVENT and START\_DATE.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. REPORTED\_EVENT: Adverse event, as in ae.csv
5. START\_DATE: Start date, as in ae.csv
6. AE\_NUMBER: AE number, counting each subject's events in order of start date
7. RELATIONSHIP: Investigator's assessment of the relationship to study intervention
8. ACTION\_TAKEN: Action taken with study intervention: Dose not changed, or Not applicable for events starting on or after the last dose
9. TREATMENT\_GIVEN: Whether treatment was given for the event
10. TREATMENT\_NAME: Medication given
11. TREATMENT\_DOSE: Dose
12. TREATMENT\_UNIT: Unit of dose
13. TREATMENT\_FORM: Dosage form
14. TREATMENT\_FREQUENCY: Frequency (QD, BID, PRN)
15. TREATMENT\_ROUTE: Route
16. TREATMENT\_START: Start date of the medication (the event's start date)
17. TREATMENT\_END: End date of the medication (the event's end date)
18. OUTCOME: Outcome of the event
19. EVENT\_OF\_SPECIAL\_INTEREST: Whether the event is an event of special interest (allergic reactions, protocol section 7.3.8)
20. ER\_VISIT: Whether the subject went to an emergency room for the event
21. ER\_VISIT\_DATE: Date of the emergency room visit
22. SAE\_DEATH: SAE criterion: results in death (serious events only)
23. SAE\_LIFE\_THREATENING: SAE criterion: life-threatening (serious events only)
24. SAE\_HOSPITALISATION: SAE criterion: requires or prolongs hospitalisation (serious events only)
25. SAE\_DISABILITY: SAE criterion: persistent or significant disability (serious events only)
26. SAE\_CONGENITAL\_ANOMALY: SAE criterion: congenital anomaly (serious events only)
27. SAE\_OTHER\_IMPORTANT: SAE criterion: other important medical event (serious events only)
28. ADMISSION\_DATE: Hospital admission date
29. DISCHARGE\_DATE: Hospital discharge date
30. REPORTED\_WITHIN\_24H: Whether a serious event was reported to the sponsor within 24 hours

### **sample\_tracking.csv** *(version 4)*
One record per blood tube collected, for every visit with laboratory tests (including screen failures and unscheduled visits): when it was collected, shipped and received by the central laboratory, and its condition.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Visit
5. ACCESSION\_NUMBER: Accession number of the collection; shared by all tubes from one visit
6. TUBE\_ID: Tube identifier (accession number and tube number)
7. TUBE\_TYPE: Serum separator tube, EDTA tube, Sodium citrate tube or Serum separator tube (serology)
8. SPECIMEN\_TYPE: SERUM, WHOLE BLOOD or PLASMA
9. VOLUME\_ML: Volume collected (mL)
10. COLLECTION\_DATE: Date of collection
11. COLLECTION\_TIME: Time of collection (HH:MM)
12. SHIPPED\_DATE: Date shipped to the central laboratory
13. RECEIVED\_DATE: Date received by the central laboratory
14. CONDITION\_ON\_RECEIPT: Acceptable, Hemolyzed, Lipemic, Clotted or Underfilled

### **screening\_log.csv** *(version 4)*
One record per person screened: the 300 randomised subjects and the screen failures, sorted by screening date (eCRF form 1). Screen failures are numbered after the randomised subjects (SUBJ301 onwards).
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. SCREENING\_DATE: Date of the screening visit
5. CONSENT\_OBTAINED: Whether written informed consent was obtained
6. CONSENT\_DATE: Date informed consent was signed (the screening date). May contain an entry error
7. CONSENT\_BY: Initials of the person who obtained consent
8. ELIGIBILITY\_DATE: Date eligibility was assessed
9. SCREENING\_OUTCOME: Randomised or Screen failure
10. AGE: Age at consent (screen failures only; for randomised subjects see subjects.csv)
11. SEX: Sex (screen failures only)
12. RACE: Race (screen failures only)
13. ETHNICITY: Ethnicity (screen failures only)

### **social\_history.csv** *(version 4)*
One record per randomised subject, collected at screening.
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. ASSESSMENT\_DATE: Date of the assessment (the screening date)
5. TOBACCO\_USE: Never, Former or Current (capitalisation may vary)
6. TOBACCO\_PRODUCT: Type of tobacco used
7. CIGARETTES\_PER\_DAY: Cigarettes smoked per day
8. TOBACCO\_START: Year tobacco use started (UN-UNK-YYYY)
9. TOBACCO\_STOP: Year tobacco use stopped, for former users (UN-UNK-YYYY)
10. ALCOHOL\_USE: Never, Former or Current (capitalisation may vary). Subjects with alcohol-associated liver disease are former drinkers
11. ALCOHOL\_UNITS\_PER\_WEEK: Units of alcohol per week, for current drinkers
12. ALCOHOL\_STOP: Year alcohol use stopped, for former drinkers (UN-UNK-YYYY)
13. CAFFEINE\_CUPS\_PER\_DAY: Cups of caffeinated drinks per day
14. RECREATIONAL\_DRUGS: Never or Former
15. EDUCATION: Highest level of education
16. EMPLOYMENT: Employment status

### **study\_exit.csv** *(version 4)*
One record per randomised subject (eCRF form 12).
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. COMPLETION\_STATUS: Completed or Discontinued early. Every subject completes, because the generator has no withdrawals
5. COMPLETION\_DATE: Date of last contact: the last visit attended, or the end of an adverse event if later. May contain an entry error
6. DISCONTINUATION\_REASON: Primary reason for early discontinuation (always blank)
7. LAST\_DOSE\_DATE: Date of the last dose received. May contain an entry error
8. FOLLOWUP\_COMPLETED: Whether the follow-up visit was attended
9. VITAL\_STATUS: Vital status at the end of the study (Alive)

### **study\_metadata.csv**
1. STUDY\_ID: ID of the clinical trial
2. PHASE: Phase of the clinical trial
3. STUDY\_TYPE: Study design of clinical trial
4. N\_SUBJECTS: Number of subjects enrolled
5. N\_SITES: Number of sites participating
6. COUNTRY: Country in which the clinical trial is taking place
7. SEED: Random seed number used to generate the synthetic clinical trial data

### **subjects.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. AGE: Age of subject
5. SEX: Sex of subject
6. RACE: Race of the subject
7. ETHNICITY: Ethnicity of the subject
8. ENROLLED\_ON: Date of subject enrollment

### **visits.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Type of visit
5. VISIT\_DATE: Date of visit

### **vitals.csv**
1. SUBJECT\_NUM: Subject serial number
2. SUBJECT\_ID: Unique subject identifier
3. SITE\_ID: Study site identifier
4. VISIT\_TYPE: Type of visit
5. VISIT\_DATE: Date of visit
6. TEST: Test code
7. TEST\_NAME: Full name of test parameter
8. RESULT: Measured value of test parameter
9. UNIT: Unit in which the test parameter is measured
