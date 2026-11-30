# Importing relevant libraries
from pathlib import Path
from datetime import datetime, timedelta
import pandas as pd
import random

# Details about the trial
STUDY_CONFIG = {
    "STUDY_ID": "LORNA",                                                        # Name of CT
    "PHASE": "Phase II",                                                        # Phase of CT
    "STUDY_TYPE": "PARALLEL",                                                   # Design of CT
    "N_SUBJECTS": 300,                                                          # Number of subjects enrolled
    "N_SITES": 4,                                                               # Number of study sites involved
    "COUNTRY": "USA"                                                            # Country where the trial takes place
}

# Output lists for study data (the 10 files produced since version 3)
study_metadata = []                                                             # Creates the list study_metadata
subjects = []                                                                   # Creates the list subjects
medical_history = []                                                            # Creates the list medical_history
concom_med = []                                                                 # Creates the list concom_med
exposure = []                                                                   # Creates the list exposure
visits = []                                                                     # Creates the list visits
protocol_deviations = []                                                        # Creates the list protocol deviations
labs = []                                                                       # Creates the list labs
vitals = []                                                                     # Creates the list vitals
adverse_events = []                                                             # Creates the list adverse_events

# Output lists for the files added in version 4
screening_log = []                                                              # Everyone screened, including screen failures
eligibility_checklist = []                                                      # Every inclusion and exclusion criterion for everyone screened
iwrs_transactions = []                                                          # Randomisation and kit assignments from the IWRS vendor
drug_administration = []                                                        # Study drug administration log, with kit numbers
hepatology_history = []                                                         # Chronic liver disease history at screening
social_history = []                                                             # Tobacco, alcohol, caffeine, drugs, education, employment
reproductive_status = []                                                        # Childbearing potential, contraception and urine pregnancy tests
physical_exam = []                                                              # Physical examinations and height
ecg_tracings = []                                                               # 12-lead ECG measurements and interpretation
lab_abnormality_review = []                                                     # Investigator review of out-of-range laboratory results
lab_vendor_transfer = []                                                        # Extra central laboratory results
sample_tracking = []                                                            # Every blood tube collected, shipped and received
safety_event_details = []                                                       # Follow-up details for each adverse event
liver_symptom_log = []                                                          # Disease-related events that are not adverse events
monitoring_findings = []                                                        # Deviations found by the site monitor
study_exit = []                                                                 # End-of-study form

# Internal lists used to link the version 4 data to the version 3 data (not exported)
subject_context = []                                                            # Everything known about each randomised subject
screen_failures = []                                                            # Everything known about each screen failure
lab_collections = []                                                            # Every blood collection (visit) with its accession number

# Defines the output directory to store CSV files
OUTPUT_DIR = "raw_data"
output = Path(OUTPUT_DIR)
output.mkdir(exist_ok=True)

# Randomly generates data for the given seed number
SEED = input("Input a random number between 1 and 10000: ")
random.seed(SEED)

# Treatment arms
ARMS = {
    "Treatment 1": {
        "treatment": "Drug A",
        "code": "DRGA"
    },
    "Treatment 2": {
        "treatment": "Drug B",
        "code": "DRGB"
    },
    "Control": {
        "treatment": "Placebo",
        "code": "PLC"
    }
}

# Study sites involved
SITES = [
    f"SITE{i:03d}" for i in range(1,5)
]

# Study visit schedule
VISITS = [
    ("SCREENING", -14),
    ("BASELINE", 0),
    ("WEEK 4", 28),
    ("WEEK 8", 56),
    ("WEEK 12", 84),
    ("FOLLOW-UP", 112)
]

# Details about subjects
SEXES = [
    "Male",
    "male",
    "Man",
    "man",
    "Female",
    "female",
    "Woman",
    "woman",
    "Intersex",
    "Unknown",
    "Not specified"
]                                                                   # Sex
RACES = [
    "White",
    "WHITE",
    "white",
    "ASIAN",
    "asian",
    "Black or African American",
    "BLACK OR AFRICAN AMERICAN",
    "AFRICAN AMERICAN",
    "OTHER",
    "other"
]                                                                   # Race
ETHNICITIES = [
    "Hispanic or Latino",
    "Not Hispanic or Latino",
    "HISPANIC",
    "Hispanic not Latino",
    "NOT HISPANIC NOT LATINO"
]                                                             # Ethnicity

MED_HIST = {
    "Hypertension": 0.40,
    "Type 2 Diabetes": 0.20,
    "Hyperlipidemia": 0.25,
    "Stroke": 0.05
}                                                                # Medical history
MED_HIST_RATE = 0.30

# Order in which a subject's conditions are written. Version 3 used a Python set, whose order could change between
# runs; this fixed order reproduces the reference files in 02-raw-data for seed 1345.
CONDITION_ORDER = [
    "Hypertension",
    "Stroke",
    "Type 2 Diabetes",
    "Hyperlipidemia"
]

CON_MED = {
    "Lisinopril": {
        "unit": "mg",
        "doses": {
            2.5: 0.05,
            5: 0.15,
            10: 0.35,
            20: 0.35,
            40: 0.10,
        },
        "formulations": {
            "Tablet": 1.00,
        },
        "frequencies": {
            "QD": 0.95,
            "BID": 0.05,
        },
    },

    "Metformin": {
        "unit": "mg",
        "doses": {
            500: 0.45,
            850: 0.10,
            1000: 0.45,
        },
        "formulations": {
            "Immediate-release tablet": 0.70,
            "Extended-release tablet": 0.30,
        },
        "frequencies": {
            "QD": 0.30,
            "BID": 0.65,
            "TID": 0.05,
        },
    },

    "Simvastatin": {
        "unit": "mg",
        "doses": {
            5: 0.05,
            10: 0.25,
            20: 0.40,
            40: 0.30,
        },
        "formulations": {
            "Tablet": 1.00,
        },
        "frequencies": {
            "QD": 1.00,
        },
    },

    "Losartan": {
        "unit": "mg",
        "doses": {
            25: 0.20,
            50: 0.55,
            100: 0.25,
        },
        "formulations": {
            "Tablet": 1.00,
        },
        "frequencies": {
            "QD": 0.90,
            "BID": 0.10,
        },
    },
}                                                                 # Concomitant medication
MED_TO_CONMED = {
    "Hypertension": "Lisinopril",
    "Type 2 Diabetes": "Metformin",
    "Hyperlipidemia": "Simvastatin",
    "Stroke": "Losartan"
}                                                           # Mapping medical history to concomitant medication

# Laboratory test results and findings
LABS = {
    "ALT": ("Alanine Aminotransferase", 7, 56, "U/L"),
    "AST": ("Aspartate Aminotransferase", 8, 48, "U/L"),
    "CRP": ("C-Reactive Protein", 0, 10, "mg/L"),
    "HGB": ("Hemoglobin", 12, 17.5, "g/dL")
}                                                                    # Lab test value ranges
VS = {
    "SYSBP": ("Systolic BP", "mmHg"),
    "DIABP": ("Diastolic BP", "mmHg"),
    "HR": ("Heart Rate", "bpm"),
    "TEMP": ("Temperature", "C"),
    "WEIGHT": ("Weight", "kg"),
    "RESP": ("Respiratory Rate", "breaths/min")
}                                                                      # Vital signs

# Effects of each treatment on test parameters
TREATMENT_EFFECTS = {

    "Drug A": {
        "ALT": {
            "trend": "decrease",
            "slope": (1.0, 1.5),
            "noise": 2.0,
            "minimum": 5,
        },
        "AST": {
            "trend": "decrease",
            "slope": (0.8, 1.3),
            "noise": 2.0,
            "minimum": 5,
        },
        "CRP": {
            "trend": "decrease",
            "slope": (0.3, 0.7),
            "noise": 0.8,
            "minimum": 0.1,
        },
        "HGB": {
            "trend": "stable",
            "shift": (-0.15, 0.15),
            "noise": 0.3,
            "minimum": 5,
        },
    },
    "Drug B": {
        "ALT": {
            "trend": "decrease",
            "slope": (0.5, 1.0),
            "noise": 2.0,
            "minimum": 5,
        },
        "AST": {
            "trend": "decrease",
            "slope": (0.4, 0.8),
            "noise": 2.0,
            "minimum": 5,
        },
        "CRP": {
            "trend": "decrease",
            "slope": (0.2, 0.4),
            "noise": 0.8,
            "minimum": 0.1,
        },
        "HGB": {
            "trend": "stable",
            "shift": (-0.10, 0.10),
            "noise": 0.3,
            "minimum": 5,
        },
    },
    "Placebo": {
        "ALT": {
            "trend": "decrease",
            "slope": (0.00, 0.20),
            "noise": 2.0,
            "minimum": 5,
        },
        "AST": {
            "trend": "decrease",
            "slope": (0.00, 0.20),
            "noise": 2.0,
            "minimum": 5,
        },
        "CRP": {
            "trend": "decrease",
            "slope": (0.00, 0.10),
            "noise": 0.8,
            "minimum": 0.1,
        },
        "HGB": {
            "trend": "stable",
            "shift": (-0.10, 0.10),
            "noise": 0.3,
            "minimum": 5,
        },
    },
}

AE_PROFILE = {
    "Drug A": {
        "events": {
            "Headache": {
                "incidence": 0.18,
                "severity_probs": {
                    "Mild": 0.70,
                    "Moderate": 0.25,
                    "Severe": 0.05,
                },
                "serious_prob": 0.001,
            },
            "Dizziness": {
                "incidence": 0.10,
                "severity_probs": {
                    "Mild": 0.60,
                    "Moderate": 0.35,
                    "Severe": 0.05,
                },
                "serious_prob": 0.002,
            },
            "Fatigue": {
                "incidence": 0.15,
                "severity_probs": {
                    "Mild": 0.65,
                    "Moderate": 0.30,
                    "Severe": 0.05,
                },
                "serious_prob": 0.001,
            },
            "Nausea": {
                "incidence": 0.12,
                "severity_probs": {
                    "Mild": 0.75,
                    "Moderate": 0.20,
                    "Severe": 0.05,
                },
                "serious_prob": 0.001,
            },
            "Allergy": {
                "incidence": 0.03,
                "severity_probs": {
                    "Mild": 0.50,
                    "Moderate": 0.35,
                    "Severe": 0.15,
                },
                "serious_prob": 0.1,
            },
        },
    },

    "Drug B": {
        "events": {
            "Headache": {
                "incidence": 0.09,
                "severity_probs": {
                    "Mild": 0.80,
                    "Moderate": 0.18,
                    "Severe": 0.02,
                },
                "serious_prob": 0.001,
            },
            "Fatigue": {
                "incidence": 0.07,
                "severity_probs": {
                    "Mild": 0.75,
                    "Moderate": 0.22,
                    "Severe": 0.03,
                },
                "serious_prob": 0.001,
            },
            "Nausea": {
                "incidence": 0.05,
                "severity_probs": {
                    "Mild": 0.80,
                    "Moderate": 0.18,
                    "Severe": 0.02,
                },
                "serious_prob": 0.001,
            },
        },
    },

    "Placebo": {
        "events": {
            "Headache": {
                "incidence": 0.10,
                "severity_probs": {
                    "Mild": 0.90,
                    "Moderate": 0.09,
                    "Severe": 0.01,
                },
                "serious_prob": 0.0005,
            },
        },
    },
}                                                              # Safety profile for each treatment
AE_VISITS = [
            ("BASELINE", 0),
            ("WEEK 4", 28),
            ("WEEK 8", 56),
            ("WEEK 12", 84)
        ]                                                               # Setting possible visits to report adverse events

# ======================================================================================================================
# Settings for the data added in version 4
# ======================================================================================================================

DOSING_VISITS = ["BASELINE", "WEEK 4", "WEEK 8", "WEEK 12"]                    # Visits at which study drug is given
FEMALE_SEXES = ["Female", "female", "Woman", "woman"]                          # Spellings in SEXES that mean female
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

# Initials of the staff at each site who obtain consent, review results and so on (three per site)
STAFF_INITIALS = ["JM", "AK", "RP", "LT", "DW", "MS", "HB", "CN", "EV", "GO", "PF", "RS"]
SITE_STAFF = {
    site: [STAFF_INITIALS[(3 * k + j) % len(STAFF_INITIALS)] for j in range(3)]
    for k, site in enumerate(SITES)
}

# Screening and eligibility (eCRF form 2)
SCREEN_FAIL_RATE = 0.15                                                         # Share of screened people who are not randomised
ELIGIBILITY_CRITERIA = [
    ("Inclusion", 1, "Aged 18 to 85 years at the time of informed consent"),
    ("Inclusion", 2, "Any sex or gender identity, including male, female or intersex"),
    ("Inclusion", 3, "Resides in the United States (any race or ethnicity)"),
    ("Inclusion", 4, "Documented diagnosis of chronic liver disease (CLD) requiring ongoing medical management"),
    ("Inclusion", 5, "Any permitted background therapy has been stable before enrollment"),
    ("Inclusion", 6, "Screening laboratory values (ALT, AST, CRP, HGB and routine chemistry/hematology) within "
                     "protocol-defined safety limits"),
    ("Inclusion", 7, "Baseline vital signs within clinically acceptable ranges"),
    ("Inclusion", 8, "Willing and able to comply with study procedures"),
    ("Inclusion", 9, "Written informed consent obtained before study-specific procedures"),
    ("Exclusion", 1, "Significant uncontrolled medical condition that may affect safety, participation or "
                     "interpretation of results"),
    ("Exclusion", 2, "Acute liver failure, decompensated cirrhosis, planned liver transplantation, or rapidly "
                     "progressive liver disease"),
    ("Exclusion", 3, "Clinically significant hepatic impairment, or ALT/AST above protocol-defined thresholds"),
    ("Exclusion", 4, "Clinically significant hematologic abnormality, including HGB below protocol-defined safety "
                     "limits"),
    ("Exclusion", 5, "Active systemic infection or uncontrolled inflammatory disorder likely to affect CRP"),
    ("Exclusion", 6, "Recent major cardiovascular event or unstable cardiovascular disease"),
    ("Exclusion", 7, "Recent stroke, or stroke-related instability requiring acute management"),
    ("Exclusion", 8, "Prohibited medication or investigational therapy, or recent participation in another "
                     "interventional trial"),
    ("Exclusion", 9, "Major change in background medication during screening"),
    ("Exclusion", 10, "Pregnant or breastfeeding"),
    ("Exclusion", 11, "Of reproductive potential and not willing to use effective contraception"),
    ("Exclusion", 12, "Substance abuse or other condition that may impair adherence"),
    ("Exclusion", 13, "Any condition preventing reliable completion of study procedures"),
]
SCREEN_FAIL_REASONS = {
    ("Exclusion", 3): 0.22,
    ("Exclusion", 2): 0.12,
    ("Exclusion", 5): 0.12,
    ("Exclusion", 4): 0.10,
    ("Inclusion", 4): 0.10,
    ("Exclusion", 8): 0.08,
    ("Inclusion", 8): 0.08,
    ("Exclusion", 12): 0.06,
    ("Exclusion", 10): 0.05,
    ("Inclusion", 1): 0.04,
    ("Exclusion", 6): 0.03,
}                                                                               # Main reason a screened person fails
SECOND_FAIL_REASONS = [("Inclusion", 8), ("Exclusion", 13), ("Exclusion", 1)]   # Possible second reason (10% of failures)
SECOND_FAIL_RATE = 0.10
FAIL_COMMENTS = {
    ("Inclusion", 1): "Age {age} years at consent",
    ("Inclusion", 4): "No documented diagnosis of chronic liver disease in medical records",
    ("Inclusion", 8): "Participant unable to commit to the visit schedule",
    ("Exclusion", 1): "Uncontrolled congestive heart failure",
    ("Exclusion", 2): "Decompensated cirrhosis with ascites on screening ultrasound",
    ("Exclusion", 3): "Screening ALT {ALT} U/L, AST {AST} U/L",
    ("Exclusion", 4): "Screening HGB {HGB} g/dL",
    ("Exclusion", 5): "Screening CRP {CRP} mg/L; active urinary tract infection",
    ("Exclusion", 6): "Hospitalised for unstable angina within the last 3 months",
    ("Exclusion", 8): "Receiving oral prednisone for rheumatoid arthritis",
    ("Exclusion", 10): "Positive serum pregnancy test at screening",
    ("Exclusion", 12): "Opioid use disorder within the last 12 months",
    ("Exclusion", 13): "Planned relocation out of state during the study period",
}                                                                               # Investigator comment for a failed criterion

# Chronic liver disease history
CLD_AETIOLOGIES = {
    "Metabolic dysfunction-associated steatotic liver disease": 0.45,
    "Chronic hepatitis C": 0.18,
    "Chronic hepatitis B": 0.10,
    "Alcohol-associated liver disease": 0.15,
    "Autoimmune hepatitis": 0.07,
    "Primary biliary cholangitis": 0.05,
}
DIAGNOSIS_METHODS = {
    "Liver biopsy": 0.35,
    "Transient elastography": 0.40,
    "Ultrasound": 0.15,
    "Serology and clinical findings": 0.10,
}
FIBROSIS_STAGES = {"F0": 0.10, "F1": 0.25, "F2": 0.30, "F3": 0.20, "F4": 0.15}  # METAVIR stage; F4 is cirrhosis
STIFFNESS_BY_STAGE = {
    "F0": (4.0, 6.0),
    "F1": (5.5, 7.5),
    "F2": (7.0, 9.5),
    "F3": (9.5, 12.5),
    "F4": (12.5, 30.0),
}                                                                               # Liver stiffness range (kPa) for each stage
STEATOSIS_GRADES = {"S1": 0.40, "S2": 0.35, "S3": 0.25}
DATE_PRECISION = {"full": 0.40, "month": 0.40, "year": 0.20}                    # How much of a historical date is known
ELASTOGRAPHY_RATE = 0.85                                                        # Share with a recent liver stiffness result

# Extra central laboratory tests (vendor code: name, panel, specimen, unit, low, high)
EXTRA_LABS = {
    "TBIL": ("Total Bilirubin", "CHEMISTRY", "SERUM", "mg/dL", 0.1, 1.2),
    "ALB": ("Albumin", "CHEMISTRY", "SERUM", "g/dL", 3.5, 5.0),
    "ALKP": ("Alkaline Phosphatase", "CHEMISTRY", "SERUM", "U/L", 44, 147),
    "CREA": ("Creatinine", "CHEMISTRY", "SERUM", "mg/dL", 0.6, 1.3),
    "PLT": ("Platelet Count", "HEMATOLOGY", "WHOLE BLOOD", "10^9/L", 150, 400),
    "WBC": ("White Blood Cell Count", "HEMATOLOGY", "WHOLE BLOOD", "10^9/L", 4.0, 11.0),
    "INR": ("Prothrombin Time INR", "COAGULATION", "PLASMA", "", 0.8, 1.2),
}
QUALITATIVE_LABS = {
    "HBSAG": ("Hepatitis B Surface Antigen", "SEROLOGY", "SERUM", ""),
    "HCVAB": ("Hepatitis C Virus Antibody", "SEROLOGY", "SERUM", ""),
    "HCVRNA": ("HCV RNA, Quantitative PCR", "VIROLOGY", "SERUM", "IU/mL"),
    "HCVGT": ("HCV Genotype", "VIROLOGY", "SERUM", ""),
    "HCGS": ("hCG, Serum, Qualitative", "PREGNANCY", "SERUM", ""),
}
HCV_GENOTYPES = {"1a": 0.45, "1b": 0.25, "2": 0.10, "3": 0.15, "4": 0.05}
HCV_VIRAEMIC_RATE = 0.80                                                        # Share of hepatitis C subjects with detectable RNA
PAST_HCV_RATE = 0.02                                                            # Other subjects with a cleared past infection

# Blood tubes (tube code: description, specimen, nominal volume in mL, possible conditions on receipt)
TUBES = {
    "SST": ("Serum separator tube", "SERUM", 5.0, {"Acceptable": 0.965, "Hemolyzed": 0.025, "Lipemic": 0.010}),
    "EDTA": ("EDTA tube", "WHOLE BLOOD", 3.0, {"Acceptable": 0.990, "Clotted": 0.010}),
    "CIT": ("Sodium citrate tube", "PLASMA", 2.7, {"Acceptable": 0.980, "Underfilled": 0.020}),
    "SST2": ("Serum separator tube (serology)", "SERUM", 5.0, {"Acceptable": 0.980, "Hemolyzed": 0.020}),
}
LATE_SHIPMENT_RATE = 0.015                                                      # Shipments sent 3 to 6 days late

# Investigator review of out-of-range laboratory results (eCRF form 7)
CLIN_SIG_RATE = 0.08                                                            # Share judged clinically significant
REPEAT_RATE = 0.30                                                              # Share repeated even if not significant

# Social history
TOBACCO_USE = {"Never": 0.50, "Former": 0.30, "Current": 0.20}
ALCOHOL_USE = {"Never": 0.25, "Former": 0.15, "Current": 0.60}
DRUG_USE = {"Never": 0.88, "Former": 0.12}
EDUCATION = {
    "Less than high school": 0.08,
    "High school diploma": 0.30,
    "Some college": 0.25,
    "Bachelor's degree": 0.25,
    "Postgraduate degree": 0.12,
}
EMPLOYMENT = {"Employed full time": 0.50, "Employed part time": 0.15, "Unemployed": 0.10, "Unable to work": 0.10,
              "Retired": 0.15}

# Reproductive status of female participants
CONTRACEPTION = {
    "Combined oral contraceptive": 0.30,
    "Progestogen implant": 0.10,
    "Hormonal intrauterine system": 0.15,
    "Copper intrauterine device": 0.15,
    "Barrier method with spermicide": 0.15,
    "Vasectomised partner": 0.15,
}

# Physical examination (body system: chance of an abnormal finding at screening, possible findings)
PE_SYSTEMS = {
    "General appearance": (0.02, ["Obese habitus"]),
    "Skin": (0.10, ["Palmar erythema", "Spider angiomas", "Excoriations from scratching"]),
    "Head, eyes, ears, nose and throat": (0.03, ["Dental caries", "Mild scleral icterus"]),
    "Neck and lymph nodes": (0.01, ["Small mobile cervical lymph node"]),
    "Cardiovascular": (0.03, ["Grade 1/6 systolic murmur"]),
    "Respiratory": (0.02, ["Scattered expiratory wheeze"]),
    "Abdomen": (0.15, ["Hepatomegaly", "Mild right upper quadrant tenderness", "Splenomegaly"]),
    "Musculoskeletal": (0.04, ["Reduced range of motion, right knee"]),
    "Neurological": (0.02, ["Reduced vibration sense in both feet"]),
    "Extremities": (0.05, ["Mild bilateral ankle oedema"]),
}
BRIEF_PE_SYSTEMS = ["General appearance", "Skin", "Cardiovascular", "Respiratory", "Abdomen"]  # Follow-up exam
PE_PERSIST_RATE = 0.80                                                          # Screening findings still present at follow-up

# ECG (parameter: name, unit) and findings for abnormal, not clinically significant tracings
ECG_PARAMETERS = {
    "HR": ("Heart rate", "beats/min"),
    "RR": ("RR interval", "msec"),
    "PR": ("PR interval", "msec"),
    "QRS": ("QRS duration", "msec"),
    "QT": ("QT interval", "msec"),
    "QTCF": ("QTcF interval", "msec"),
}
ECG_VISITS = ["SCREENING", "WEEK 12"]
ECG_FINDINGS = ["Incomplete right bundle branch block", "Left axis deviation", "Nonspecific T wave changes"]
ECG_ABNORMAL_RATE = 0.10

# Treatment given for adverse events (event: chance of treatment, medication details)
AE_TREATMENTS = {
    "Headache": (0.60, ("Acetaminophen", 500, "mg", "Tablet", "PRN", "Oral")),
    "Nausea": (0.40, ("Ondansetron", 4, "mg", "Tablet", "BID", "Oral")),
    "Dizziness": (0.10, ("Meclizine", 25, "mg", "Tablet", "QD", "Oral")),
    "Allergy": (0.80, ("Cetirizine", 10, "mg", "Tablet", "QD", "Oral")),
}
SEVERE_ALLERGY_TREATMENT = ("Prednisone", 40, "mg", "Tablet", "QD", "Oral")    # A prohibited medication (protocol 6.3)
AE_RELATIONSHIP = {
    "active": {"Definitely related": 0.05, "Probably related": 0.25, "Possibly related": 0.45,
               "Unlikely to be related": 0.15, "Not related": 0.10},
    "Placebo": {"Possibly related": 0.10, "Unlikely to be related": 0.45, "Not related": 0.45},
}

# Disease-related events recorded instead of adverse events (protocol 7.3.5)
LIVER_EVENTS = {
    "Pruritus": {"rate": 0.08, "cirrhosis_rate": 0.08, "treatment": (0.30, ("Cholestyramine", 4, "g", "Powder", "BID", "Oral"))},
    "Muscle cramps": {"rate": 0.06, "cirrhosis_rate": 0.10, "treatment": None},
    "Right upper quadrant discomfort": {"rate": 0.05, "cirrhosis_rate": 0.05, "treatment": None},
    "Peripheral oedema": {"rate": 0.03, "cirrhosis_rate": 0.10, "treatment": (0.40, ("Spironolactone", 25, "mg", "Tablet", "QD", "Oral"))},
    "Ascites": {"rate": 0.00, "cirrhosis_rate": 0.05, "treatment": (0.70, ("Spironolactone", 50, "mg", "Tablet", "QD", "Oral"))},
}
PBC_PRURITUS_RATE = 0.10                                                        # Extra chance of pruritus in cholangitis

# Deviations found by the site monitor (other than missed visits)
OUTDATED_CONSENT_RATE = 0.01                                                    # Per subject
DOSE_BEFORE_SAMPLE_RATE = 0.01                                                  # Per dose given

# Deciding the quality of output data
QUALITY = input("Input the desired quality of output data (allowed values are CLEAN, MODERATE, and SEVERE): ")
QUALITY_SETTINGS = {
    "CLEAN": {"missing_rate": 0.00, "error_rate": 0.00},
    "MODERATE": {"missing_rate": 0.05, "error_rate": 0.05},
    "SEVERE": {"missing_rate": 0.10, "error_rate": 0.10}
}
MISSING_RATE = QUALITY_SETTINGS[QUALITY]["missing_rate"]
ERROR_RATE = QUALITY_SETTINGS[QUALITY]["error_rate"]

# Function to randomly generate missing values
def maybe_missing(value):
    if random.random() < MISSING_RATE:
        return None
    return value

# Function to randomly select a value from a dictionary using the specified probability weights
def weighted_choice(options):
    return random.choices(
        list(options.keys()),
        weights=list(options.values()),
        k=1
    )[0]

# Function to randomly generate invalid ages
def maybe_invalid_age(age):
    if random.random() < 0.01:
        return random.choice([-5, 150, 999])
    return age

# Function to generate random enrolment dates
def random_enrolment_date(subject_number):
    base = datetime(2023, 1, 1)
    return base + timedelta(days=subject_number + random.randint(0, 2))

# Function to generate random baseline lab results
def create_baseline_labs():
    return {
        "ALT": round(random.normalvariate(40, 8), 1),
        "AST": round(random.normalvariate(35, 6), 1),
        "CRP": round(random.normalvariate(5, 2), 1),
        "HGB": round(random.normalvariate(14, 1.2), 1)
    }

# Function to create random vital signs
def create_vital_signs(parameter):

    parameter = VS[parameter][0]

    # Rare extreme outliers
    if random.random() < 0.01:
        extreme_values = {
            "Systolic BP": random.choice([50, 300]),
            "Diastolic BP": random.choice([20, 200]),
            "Heart Rate": random.choice([20, 250]),
            "Respiratory Rate": random.choice([4, 60]),
            "Temperature": random.choice([32.0, 43.0]),
            "Weight": random.choice([20, 300]),
            "BMI": random.choice([10, 80])
        }

        return extreme_values[parameter]

    # Mild abnormalities
    if random.random() < 0.10:
        abnormal_values = {
            "Systolic BP": random.normalvariate(145, 15),
            "Diastolic BP": random.normalvariate(95, 10),
            "Heart Rate": random.normalvariate(105, 15),
            "Respiratory Rate": random.normalvariate(24, 4),
            "Temperature": random.normalvariate(38.2, 0.5),
            "Weight": random.normalvariate(110, 20),
            "BMI": random.normalvariate(35, 5)
        }

        return round(abnormal_values[parameter])

    # Normal values
    normal_values = {
        "Systolic BP": random.normalvariate(120, 10),
        "Diastolic BP": random.normalvariate(80, 8),
        "Heart Rate": random.normalvariate(72, 8),
        "Respiratory Rate": random.normalvariate(16, 2),
        "Temperature": random.normalvariate(36.8, 0.3),
        "Weight": random.normalvariate(80, 15),
        "BMI": random.normalvariate(27, 4)
    }

    return round(normal_values[parameter])

# Function to create subject-specific treatment response parameters which remain constant throughout the trial
def create_subject_response(treatment):

    arm = treatment["treatment"]
    profile = {}

    for lab, params in TREATMENT_EFFECTS[arm].items():

        if params["trend"] == "decrease":
            profile[lab] = {
                "trend": "decrease",
                "slope": random.uniform(*params["slope"])
            }

        elif params["trend"] == "increase":
            profile[lab] = {
                "trend": "increase",
                "slope": random.uniform(*params["slope"])
            }

        else:
            profile[lab] = {
                "trend": "stable",
                "shift": random.uniform(*params["shift"])
            }

    return profile

# Function to randomly generate effects of drugs on test parameters
def treatment_effect(test, baseline, week, response_profile, treatment):
    arm = treatment["treatment"]
    params = TREATMENT_EFFECTS[arm][test]
    subject = response_profile[test]

    # Expected values
    if subject["trend"] == "decrease":
        expected = baseline - week * subject["slope"]

    elif subject["trend"] == "increase":
        expected = baseline + week * subject["slope"]

    else:
        expected = baseline + subject["shift"]

    # Accounting for biological variability
    value = expected + random.normalvariate(0, params["noise"])

    # Preventing negative values
    return max(value, params["minimum"])

# ======================================================================================================================
# Helper functions added in version 4
#
# Every helper below draws the same random numbers whatever the quality setting, so CLEAN, MODERATE and SEVERE runs
# of one seed contain the same records; only the missing values and data entry errors differ.
# ======================================================================================================================

# Function to enter a text value inconsistently (for example "Yes" as "Y" or "yes") at the error rate
def entry_variant(value, variants):
    roll = random.random()
    variant = random.choice(variants)
    if value is not None and roll < ERROR_RATE:
        return variant
    return value

# Function to record a yes/no answer, entered inconsistently at the error rate
def yes_no(flag):
    if flag:
        return entry_variant("Yes", ["Y", "yes", "YES"])
    return entry_variant("No", ["N", "no", "NO"])

# Function to write a date as YYYY-MM-DD, entered with the wrong year or with day and month swapped at the error rate
def entry_date(date):
    roll = random.random()
    kind = random.random()
    if date is None:
        return None
    if roll < ERROR_RATE:
        if kind < 0.5 and date.day <= 12 and date.day != date.month:
            return f"{date.year:04d}-{date.day:02d}-{date.month:02d}"           # Day and month swapped
        return f"{date.year - 1:04d}-{date.month:02d}-{date.day:02d}"            # Previous year entered
    return date.strftime("%Y-%m-%d")

# Function to copy a number with two neighbouring digits swapped at the error rate (a transcription error)
def entry_number(text):
    roll = random.random()
    position = random.randrange(len(text) - 1)
    if roll < ERROR_RATE:
        digits = list(text)
        digits[position], digits[position + 1] = digits[position + 1], digits[position]
        return "".join(digits)
    return text

# Function to write a historical date the way the eCRF asks for it, with UN or UNK for an unknown day or month
def partial_date(date, precision):
    if precision == "full":
        return f"{date.day:02d}-{MONTHS[date.month - 1]}-{date.year}"
    if precision == "month":
        return f"UN-{MONTHS[date.month - 1]}-{date.year}"
    return f"UN-UNK-{date.year}"

# Function to create a random clock time (HH:MM, in 5-minute steps) between two times given in minutes after midnight
def random_time(earliest, latest):
    minutes = random.randrange(earliest, latest + 1, 5)
    return f"{minutes // 60:02d}:{minutes % 60:02d}"

# Function to create a unique random number with the given number of digits
def unique_number(used, digits):
    while True:
        number = str(random.randint(10 ** (digits - 1), 10 ** digits - 1))
        if number not in used:
            used.add(number)
            return number

# Function to return the identifier columns shared by every file
def subject_keys(person):
    return {
        "SUBJECT_NUM": person["SUBJECT_NUM"],
        "SUBJECT_ID": person["SUBJECT_ID"],
        "SITE_ID": person["SITE_ID"],
    }

# Function to return the date of the subject's last contact: the last visit attended or the end of the last adverse event
def last_contact_date(ctx):
    dates = [date for _, _, date in ctx["ATTENDED"]] + [ae["END"] for ae in ctx["AES"]]
    return max(dates)

# Function to return the dates of the doses a subject actually received
def dose_dates(ctx):
    return [date for name, _, date in ctx["ATTENDED"] if name in DOSING_VISITS]

# Function to create the routine chemistry, haematology and coagulation results taken at screening
def create_screening_chemistry(cirrhosis, decompensated=False):
    if decompensated:
        return {
            "TBIL": round(random.uniform(2.5, 5.0), 1),
            "ALB": round(random.uniform(2.4, 3.0), 1),
            "ALKP": round(random.normalvariate(140, 35)),
            "CREA": round(random.normalvariate(1.1, 0.25), 2),
            "PLT": round(random.uniform(55, 100)),
            "WBC": round(random.normalvariate(4.2, 1.0), 1),
            "INR": round(random.uniform(1.6, 2.3), 2),
        }
    if cirrhosis:
        return {
            "TBIL": round(min(max(random.normalvariate(1.2, 0.3), 0.3), 1.9), 1),      # Kept below 2 mg/dL (Child-Pugh A)
            "ALB": round(max(random.normalvariate(3.7, 0.25), 3.0), 1),
            "ALKP": round(random.normalvariate(120, 30)),
            "CREA": round(random.normalvariate(0.9, 0.18), 2),
            "PLT": round(max(random.normalvariate(120, 30), 60)),
            "WBC": round(max(random.normalvariate(4.8, 1.2), 2.0), 1),
            "INR": round(min(max(random.normalvariate(1.2, 0.1), 0.9), 1.6), 2),
        }
    return {
        "TBIL": round(max(random.normalvariate(0.8, 0.3), 0.2), 1),
        "ALB": round(random.normalvariate(4.1, 0.35), 1),
        "ALKP": round(max(random.normalvariate(95, 30), 30)),
        "CREA": round(max(random.normalvariate(0.9, 0.18), 0.4), 2),
        "PLT": round(max(random.normalvariate(230, 55), 90)),
        "WBC": round(max(random.normalvariate(6.6, 1.6), 2.5), 1),
        "INR": round(max(random.normalvariate(1.02, 0.08), 0.8), 2),
    }

# Function to calculate the Child-Pugh score from bilirubin, albumin and INR (no ascites or encephalopathy at screening)
def child_pugh_score(chem):
    bilirubin = 1 if chem["TBIL"] < 2 else (2 if chem["TBIL"] <= 3 else 3)
    albumin = 1 if chem["ALB"] > 3.5 else (2 if chem["ALB"] >= 2.8 else 3)
    inr = 1 if chem["INR"] < 1.7 else (2 if chem["INR"] <= 2.3 else 3)
    return bilirubin + albumin + inr + 1 + 1

# Function to create hepatitis B and C test results that match the cause of liver disease
def create_virology(aetiology):
    results = {
        "HBSAG": "Positive" if aetiology == "Chronic hepatitis B" else "Negative",
    }
    past_infection = random.random() < PAST_HCV_RATE
    viraemic = random.random() < HCV_VIRAEMIC_RATE
    viral_load = round(10 ** random.uniform(4.5, 7.0))
    genotype = weighted_choice(HCV_GENOTYPES)

    if aetiology == "Chronic hepatitis C":
        results["HCVAB"] = "Reactive"
        results["HCVRNA"] = viral_load if viraemic else "Not detected"         # Reflex test after a reactive antibody
        if viraemic:
            results["HCVGT"] = genotype                                         # Reflex test when RNA is detected
    elif past_infection:
        results["HCVAB"] = "Reactive"
        results["HCVRNA"] = "Not detected"
    else:
        results["HCVAB"] = "Non-reactive"
    return results

# ======================================================================================================================
# Phase 1: the version 3 data (unchanged, so the same seed still gives the same 10 files)
# ======================================================================================================================

# Function to generate clinical trial data
def generate_data():
    study_metadata.append({
        **STUDY_CONFIG,
        "SEED": SEED
    })

    for i in range(1, STUDY_CONFIG["N_SUBJECTS"] + 1):

        subjnum = i
        subjid = f"SUBJ{i:03d}"
        siteid = random.choice(SITES)
        true_age = random.randint(18, 85)                                       # The real age, kept for version 4 data
        age = maybe_invalid_age(true_age)
        sex = random.choice(SEXES)
        race = random.choice(RACES)
        ethnicity = random.choice(ETHNICITIES)
        treatment = random.choice(list(ARMS.values()))
        response_profile = create_subject_response(treatment)
        enrol_date = random_enrolment_date(subjnum)
        baseline_labs = create_baseline_labs()                                  # Creates baseline lab results

        # Keeps what is known about the subject, so the version 4 data can be linked to it
        ctx = {
            "SUBJECT_NUM": subjnum,
            "SUBJECT_ID": subjid,
            "SITE_ID": siteid,
            "TRUE_AGE": true_age,
            "SEX": sex,
            "TREATMENT": treatment,
            "RESPONSE": response_profile,
            "BASELINE_LABS": baseline_labs,
            "ENROL_DATE": enrol_date,
            "SCREEN_DATE": enrol_date + timedelta(days=-14),
            "CONDITIONS": [],
            "ATTENDED": [],
            "MISSED": [],
            "LABS": [],
            "AES": [],
            "UNSCHEDULED": [],
        }
        subject_context.append(ctx)

        subjects.append({
            "SUBJECT_NUM": subjnum,
            "SUBJECT_ID": subjid,
            "SITE_ID": siteid,
            "AGE": maybe_missing(age),
            "SEX": maybe_missing(sex),
            "RACE": maybe_missing(race),
            "ETHNICITY": maybe_missing(ethnicity),
            "ENROLLED_ON": enrol_date.date()
        })

        exposure.append({
            "SUBJECT_NUM": subjnum,
            "SUBJECT_ID": subjid,
            "SITE_ID": siteid,
            "TREATMENT_ARM": treatment["treatment"],
            "ARM_CODE": treatment["code"],
            "START_DATE": enrol_date.date(),
            "END_DATE": (enrol_date + timedelta(days=84)).date()
        })

        if random.random() < MED_HIST_RATE:                                     # Decides whether the subject has any medical history

            assigned_conditions = set()

            for med_hist, prevalence in MED_HIST.items():                       # Independently assigns each condition
                if random.random() < prevalence:
                    assigned_conditions.add(med_hist)

            if not assigned_conditions:                                     # Guarantees at least one condition
                assigned_conditions.add(
                    random.choices(
                        list(MED_HIST.keys()),
                        weights=list(MED_HIST.values()),
                        k=1
                    )[0]
                )

            # Creates medical history and concomitant medication records, in a fixed order
            for med_hist in sorted(assigned_conditions, key=CONDITION_ORDER.index):

                ctx["CONDITIONS"].append(med_hist)

                medical_history.append({
                    "SUBJECT_NUM": subjnum,
                    "SUBJECT_ID": subjid,
                    "SITE_ID": siteid,
                    "MEDICAL_BG": med_hist
                })

                drug = MED_TO_CONMED[med_hist]
                drug_info = CON_MED[drug]

                concom_med.append({
                    "SUBJECT_NUM": subjnum,
                    "SUBJECT_ID": subjid,
                    "SITE_ID": siteid,
                    "MEDICATION": drug,
                    "DOSE": weighted_choice(drug_info["doses"]),
                    "UNIT": drug_info["unit"],
                    "FORMULATION": weighted_choice(drug_info["formulations"]),
                    "FREQUENCY": weighted_choice(drug_info["frequencies"]),
                })

        for visit_name, offset in VISITS:

            visit_date = enrol_date + timedelta(days=offset)                    # Offset represents days after enrolment

            if visit_name not in ("SCREENING", "BASELINE") and random.random() < 0.05:
                protocol_deviations.append({
                    "SUBJECT_NUM": subjnum,
                    "SUBJECT_ID": subjid,
                    "SITE_ID": siteid,
                    "ERROR": "Missed visit",
                    "VISIT_TYPE": visit_name,
                    "VISIT_DATE": visit_date.date()
                })

                ctx["MISSED"].append((visit_name, offset, visit_date))
                continue

            ctx["ATTENDED"].append((visit_name, offset, visit_date))

            visits.append({
                "SUBJECT_NUM": subjnum,
                "SUBJECT_ID": subjid,
                "SITE_ID": siteid,
                "VISIT_TYPE": visit_name,
                "VISIT_DATE": visit_date.date()
            })

            week = max(offset/7, 0)                                               # Converts the offset to weeks post-screening

            for test, (test_name, lln, uln, unit) in LABS.items():                # Generates lab results for each visit
                value = round(
                    treatment_effect(
                        test=test,
                        baseline=baseline_labs[test],
                        week=week,
                        response_profile=response_profile,
                        treatment=treatment,
                    ),
                    1,
                )

                labs.append({
                    "SUBJECT_NUM": subjnum,
                    "SUBJECT_ID": subjid,
                    "SITE_ID": siteid,
                    "VISIT_TYPE": visit_name,
                    "VISIT_DATE": visit_date.date(),
                    "TEST": test,
                    "TEST_NAME": test_name,
                    "RESULT": maybe_missing(value),
                    "UNIT": unit,
                    "LOWER": lln,
                    "UPPER": uln
                })

                ctx["LABS"].append({
                    "VISIT_TYPE": visit_name,
                    "OFFSET": offset,
                    "DATE": visit_date,
                    "TEST": test,
                    "VALUE": value,                                                 # The value before any was made missing
                    "REPORTED": labs[-1]["RESULT"],                                 # The value written to labs.csv
                    "LOWER": lln,
                    "UPPER": uln,
                })

            for code, (parameter, unit) in VS.items():                             # Generates vital sign values for each visit
                vitals.append({
                    "SUBJECT_NUM": subjnum,
                    "SUBJECT_ID": subjid,
                    "SITE_ID": siteid,
                    "VISIT_TYPE": visit_name,
                    "VISIT_DATE": visit_date.date(),
                    "TEST": code,
                    "TEST_NAME": parameter,
                    "RESULT": maybe_missing(create_vital_signs(code)),
                    "UNIT": unit
                })

        profile = AE_PROFILE[treatment["treatment"]]

        for event_name, event_data in profile["events"].items():

            if random.random() < event_data["incidence"]:
                severity = random.choices(
                    population=list(event_data["severity_probs"].keys()),
                    weights=list(event_data["severity_probs"].values()),
                    k=1
                )[0]

                serious = random.random() < event_data["serious_prob"]

                # Choose the visit where AE starts
                ae_visit, ae_offset = random.choice(AE_VISITS)

                ae_visit_date = enrol_date + timedelta(days=ae_offset)

                start_delay = random.randint(0, 3)
                started_on = ae_visit_date + timedelta(days=start_delay)
                duration = random.randint(0, 2)
                ended_on = started_on + timedelta(days=duration)

                adverse_events.append({
                    "SUBJECT_NUM": subjnum,
                    "SUBJECT_ID": subjid,
                    "SITE_ID": siteid,
                    "TREATMENT": treatment["treatment"],
                    "VISIT": ae_visit,
                    "REPORTED_EVENT": event_name,
                    "SEVERITY": severity.upper(),
                    "SERIOUS": "YES" if serious else "NO",
                    "START_DATE": started_on.date(),
                    "END_DATE": ended_on.date()
                })

                ctx["AES"].append({
                    "EVENT": event_name,
                    "SEVERITY": severity,
                    "SERIOUS": serious,
                    "START": started_on,
                    "END": ended_on,
                })

# ======================================================================================================================
# Phase 2: the data added in version 4, linked to the subjects, visits and events created in phase 1
# ======================================================================================================================

# Function to create the screen failures, the screening log and the eligibility checklist
def generate_screening():

    n_enrolled = len(subject_context)
    n_failures = round(n_enrolled * SCREEN_FAIL_RATE / (1 - SCREEN_FAIL_RATE))
    first = min(ctx["SCREEN_DATE"] for ctx in subject_context)
    last = max(ctx["SCREEN_DATE"] for ctx in subject_context)
    failure_dates = sorted(
        first + timedelta(days=random.randint(0, (last - first).days)) for _ in range(n_failures)
    )

    # Creates each screen failure: who they are and why they failed
    for k, screen_date in enumerate(failure_dates, start=1):
        num = n_enrolled + k
        reasons = [weighted_choice(SCREEN_FAIL_REASONS)]
        second_roll = random.random()
        second = random.choice(SECOND_FAIL_REASONS)
        if second_roll < SECOND_FAIL_RATE and second not in reasons:
            reasons.append(second)

        if ("Inclusion", 1) in reasons:
            true_age = random.choice([86, 87, 88, 89, 90])                     # Too old to take part
        elif ("Exclusion", 10) in reasons:
            true_age = random.randint(18, 45)
        else:
            true_age = random.randint(18, 85)

        sex = random.choice(FEMALE_SEXES) if ("Exclusion", 10) in reasons else random.choice(SEXES)
        aetiology = None if ("Inclusion", 4) in reasons else weighted_choice(CLD_AETIOLOGIES)

        # Screening laboratory results that match the reason for failure
        core = create_baseline_labs()
        chem = create_screening_chemistry(cirrhosis=False, decompensated=("Exclusion", 2) in reasons)
        if ("Exclusion", 3) in reasons:
            core["ALT"] = round(56 * random.uniform(3.0, 5.0), 1)
            core["AST"] = round(48 * random.uniform(2.5, 4.5), 1)
        if ("Exclusion", 4) in reasons:
            core["HGB"] = round(random.uniform(8.0, 10.5), 1)
        if ("Exclusion", 5) in reasons:
            core["CRP"] = round(random.uniform(25, 90), 1)
        virology = create_virology(aetiology)
        if sex in FEMALE_SEXES and true_age < 50:
            virology["HCGS"] = "Positive" if ("Exclusion", 10) in reasons else "Negative"

        screen_failures.append({
            "SUBJECT_NUM": num,
            "SUBJECT_ID": f"SUBJ{num:03d}",
            "SITE_ID": random.choice(SITES),
            "SCREEN_DATE": screen_date,
            "ELIGIBILITY_DATE": screen_date + timedelta(days=random.randint(1, 10)),
            "TRUE_AGE": true_age,
            "SEX": sex,
            "RACE": random.choice(RACES),
            "ETHNICITY": random.choice(ETHNICITIES),
            "REASONS": reasons,
            "CORE_LABS": core,
            "SCREEN_CHEM": chem,
            "VIROLOGY": virology,
        })

    # Screening log: randomised subjects first (their demographics are in subjects.csv), then screen failures
    for ctx in subject_context:
        ctx["ELIGIBILITY_DATE"] = ctx["ENROL_DATE"] - timedelta(days=random.randint(1, 7))
        screening_log.append({
            **subject_keys(ctx),
            "SCREENING_DATE": ctx["SCREEN_DATE"].date(),
            "CONSENT_OBTAINED": yes_no(True),
            "CONSENT_DATE": entry_date(ctx["SCREEN_DATE"]),
            "CONSENT_BY": random.choice(SITE_STAFF[ctx["SITE_ID"]]),
            "ELIGIBILITY_DATE": ctx["ELIGIBILITY_DATE"].date(),
            "SCREENING_OUTCOME": "Randomised",
            "AGE": None,
            "SEX": None,
            "RACE": None,
            "ETHNICITY": None,
        })

    for sf in screen_failures:
        screening_log.append({
            **subject_keys(sf),
            "SCREENING_DATE": sf["SCREEN_DATE"].date(),
            "CONSENT_OBTAINED": yes_no(True),
            "CONSENT_DATE": entry_date(sf["SCREEN_DATE"]),
            "CONSENT_BY": random.choice(SITE_STAFF[sf["SITE_ID"]]),
            "ELIGIBILITY_DATE": sf["ELIGIBILITY_DATE"].date(),
            "SCREENING_OUTCOME": "Screen failure",
            "AGE": maybe_missing(sf["TRUE_AGE"]),
            "SEX": maybe_missing(sf["SEX"]),
            "RACE": maybe_missing(sf["RACE"]),
            "ETHNICITY": maybe_missing(sf["ETHNICITY"]),
        })

    screening_log.sort(key=lambda row: (row["SCREENING_DATE"], row["SUBJECT_NUM"]))

    # Eligibility checklist: every criterion for everyone screened
    for person in subject_context + screen_failures:
        failed = person.get("REASONS", [])
        no_background_roll = random.random()
        for kind, number, text in ELIGIBILITY_CRITERIA:
            criterion_failed = (kind, number) in failed
            comment = None
            if criterion_failed:
                values = {"age": person["TRUE_AGE"], **person["CORE_LABS"]}
                comment = FAIL_COMMENTS[(kind, number)].format(**values)
            elif (kind, number) == ("Inclusion", 5) and not person.get("CONDITIONS") and no_background_roll < 0.5:
                comment = "Not applicable: no background therapy"

            if kind == "Inclusion":
                response = yes_no(not criterion_failed)                         # Inclusion: "Criterion met?"
            else:
                response = yes_no(criterion_failed)                             # Exclusion: "Criterion present?"

            eligibility_checklist.append({
                **subject_keys(person),
                "ASSESSMENT_DATE": person["ELIGIBILITY_DATE"].date(),
                "CRITERION_TYPE": kind,
                "CRITERION_NO": number,
                "CRITERION_TEXT": text,
                "RESPONSE": response,
                "COMMENT": comment,
            })

# Function to create the IWRS transfer (randomisation and kit assignment) and the drug administration log
def generate_dosing():

    used_kits = set()
    transactions = []

    randomisation_order = sorted(subject_context, key=lambda c: (c["ENROL_DATE"], c["SUBJECT_NUM"]))
    for rand_no, ctx in enumerate(randomisation_order, start=1):
        ctx["RAND_NUMBER"] = f"R{rand_no:04d}"

    for ctx in subject_context:
        transactions.append({
            **subject_keys(ctx),
            "TRANSACTION_TYPE": "Randomisation",
            "TRANSACTION_DATE": ctx["ENROL_DATE"].date(),
            "VISIT_TYPE": "BASELINE",
            "RAND_NUMBER": ctx["RAND_NUMBER"],
            "KIT_NUMBER": None,
        })

        attended = {name: date for name, _, date in ctx["ATTENDED"]}
        for visit_name in DOSING_VISITS:
            kit = unique_number(used_kits, 6)
            comment_roll = random.random()

            if visit_name in attended:
                date = attended[visit_name]
                transactions.append({
                    **subject_keys(ctx),
                    "TRANSACTION_TYPE": "Kit assignment",
                    "TRANSACTION_DATE": date.date(),
                    "VISIT_TYPE": visit_name,
                    "RAND_NUMBER": ctx["RAND_NUMBER"],
                    "KIT_NUMBER": kit,
                })
                drug_administration.append({
                    **subject_keys(ctx),
                    "VISIT_TYPE": visit_name,
                    "STATUS": entry_variant("Given", ["given", "GIVEN"]),
                    "DATE_GIVEN": entry_date(date),
                    "KIT_NUMBER": maybe_missing(entry_number(kit)),             # Copied by the site from the kit label
                    "TABLETS_DISPENSED": "1",
                    "TABLETS_RETURNED": maybe_missing("0"),
                    "REASON_NOT_GIVEN": None,
                    "COMMENT": "Tablet swallowed under observation" if comment_roll < 0.03 else None,
                })
            else:
                drug_administration.append({
                    **subject_keys(ctx),
                    "VISIT_TYPE": visit_name,
                    "STATUS": entry_variant("Not given", ["not given", "NOT GIVEN"]),
                    "DATE_GIVEN": None,
                    "KIT_NUMBER": None,
                    "TABLETS_DISPENSED": "0",
                    "TABLETS_RETURNED": None,
                    "REASON_NOT_GIVEN": "Missed visit",
                    "COMMENT": "Participant did not attend the visit" if comment_roll < 0.50 else None,
                })

    # The IWRS numbers its transactions in the order they happened
    transactions.sort(key=lambda row: (row["TRANSACTION_DATE"], row["SUBJECT_NUM"], row["TRANSACTION_TYPE"] != "Randomisation"))
    for number, row in enumerate(transactions, start=1):
        iwrs_transactions.append({"TRANSACTION_ID": f"TX{number:06d}", **row})

# Function to create the chronic liver disease history and the screening chemistry and virology results
def generate_hepatology_history():

    for ctx in subject_context:
        screen_date = ctx["SCREEN_DATE"]
        aetiology = weighted_choice(CLD_AETIOLOGIES)
        stage = weighted_choice(FIBROSIS_STAGES)
        method = weighted_choice(DIAGNOSIS_METHODS)
        diagnosis_date = screen_date - timedelta(days=random.randint(365, 15 * 365))
        precision = weighted_choice(DATE_PRECISION)
        steatosis = weighted_choice(STEATOSIS_GRADES)
        elastography_roll = random.random()
        stiffness = round(random.uniform(*STIFFNESS_BY_STAGE[stage]), 1)
        elastography_date = screen_date - timedelta(days=random.randint(30, 365))

        cirrhosis = stage == "F4"
        biopsy = method == "Liver biopsy"
        elastography = method == "Transient elastography" or elastography_roll < ELASTOGRAPHY_RATE

        ctx["AETIOLOGY"] = aetiology
        ctx["CIRRHOSIS"] = cirrhosis
        ctx["SCREEN_CHEM"] = create_screening_chemistry(cirrhosis)
        ctx["VIROLOGY"] = create_virology(aetiology)

        hepatology_history.append({
            **subject_keys(ctx),
            "ASSESSMENT_DATE": screen_date.date(),
            "CLD_AETIOLOGY": aetiology,
            "DIAGNOSIS_DATE": maybe_missing(partial_date(diagnosis_date, precision)),
            "DIAGNOSIS_METHOD": method,
            "BIOPSY_DATE": partial_date(diagnosis_date, precision) if biopsy else None,
            "FIBROSIS_STAGE": stage if biopsy else None,
            "STEATOSIS_GRADE": steatosis if biopsy and aetiology in (
                "Metabolic dysfunction-associated steatotic liver disease", "Alcohol-associated liver disease") else None,
            "ELASTOGRAPHY_DATE": partial_date(elastography_date, "full") if elastography else None,
            "LIVER_STIFFNESS_KPA": maybe_missing(stiffness) if elastography else None,
            "CIRRHOSIS": yes_no(cirrhosis),
            "CHILD_PUGH_SCORE": child_pugh_score(ctx["SCREEN_CHEM"]) if cirrhosis else None,
            "CHILD_PUGH_CLASS": "A" if cirrhosis else None,
        })

# Function to create the social history (tobacco, alcohol, caffeine, recreational drugs, education and employment)
def generate_social_history():

    for ctx in subject_context:
        screen_year = ctx["SCREEN_DATE"].year
        birth_year = screen_year - ctx["TRUE_AGE"]
        alcohol_related = ctx["AETIOLOGY"] == "Alcohol-associated liver disease"

        tobacco = weighted_choice(TOBACCO_USE)
        tobacco_start = birth_year + random.randint(14, min(25, ctx["TRUE_AGE"] - 1))
        tobacco_stop = random.randint(min(tobacco_start + 2, screen_year - 1), screen_year - 1)
        cigarettes = max(1, round(random.normalvariate(12, 6)))

        alcohol = "Former" if alcohol_related and random.random() < 0.90 else weighted_choice(ALCOHOL_USE)
        if alcohol_related and alcohol == "Current":
            alcohol = "Former"                                                  # Alcohol-related disease: no current drinking
        units = max(1, round(random.uniform(1, 14)))
        alcohol_stop = screen_year - random.randint(1, 8)

        drugs = weighted_choice(DRUG_USE)
        caffeine = random.randint(0, 5)
        education = weighted_choice(EDUCATION)
        employment = weighted_choice(EMPLOYMENT)
        if ctx["TRUE_AGE"] >= 67 and random.random() < 0.75:
            employment = "Retired"

        social_history.append({
            **subject_keys(ctx),
            "ASSESSMENT_DATE": ctx["SCREEN_DATE"].date(),
            "TOBACCO_USE": entry_variant(tobacco, [tobacco.upper(), tobacco.lower()]),
            "TOBACCO_PRODUCT": "Cigarettes" if tobacco != "Never" else None,
            "CIGARETTES_PER_DAY": maybe_missing(cigarettes) if tobacco != "Never" else None,
            "TOBACCO_START": f"UN-UNK-{tobacco_start}" if tobacco != "Never" else None,
            "TOBACCO_STOP": f"UN-UNK-{tobacco_stop}" if tobacco == "Former" else None,
            "ALCOHOL_USE": entry_variant(alcohol, [alcohol.upper(), alcohol.lower()]),
            "ALCOHOL_UNITS_PER_WEEK": maybe_missing(units) if alcohol == "Current" else None,
            "ALCOHOL_STOP": f"UN-UNK-{alcohol_stop}" if alcohol == "Former" else None,
            "CAFFEINE_CUPS_PER_DAY": maybe_missing(caffeine),
            "RECREATIONAL_DRUGS": drugs,
            "EDUCATION": maybe_missing(education),
            "EMPLOYMENT": maybe_missing(employment),
        })

# Function to create childbearing potential, contraception and urine pregnancy tests for female participants
def generate_reproductive_status():

    for ctx in subject_context:
        ctx["CBP"] = False
        if ctx["SEX"] not in FEMALE_SEXES:                                      # Uses the true sex, even if it is missing in subjects.csv
            continue

        age = ctx["TRUE_AGE"]
        sterile_roll = random.random()
        cbp_roll = random.random()
        method = weighted_choice(CONTRACEPTION)
        method_start = ctx["SCREEN_DATE"] - timedelta(days=random.randint(90, 8 * 365))
        precision = weighted_choice(DATE_PRECISION)

        if age < 50:
            cbp = sterile_roll >= 0.15
            reason = None if cbp else "Surgically sterile"
            menopause = "Premenopausal"
        elif age <= 55:
            cbp = cbp_roll < 0.30
            reason = None if cbp else "Postmenopausal"
            menopause = "Premenopausal" if cbp else "Postmenopausal"
        else:
            cbp = False
            reason = "Postmenopausal"
            menopause = "Postmenopausal"
        ctx["CBP"] = cbp

        screening = ctx["SCREEN_DATE"].date()
        items = [
            ("Childbearing potential", yes_no(cbp)),
            ("Menopausal status", menopause),
        ]
        if cbp:
            items.append(("Contraception method", method))
            items.append(("Contraception start date", partial_date(method_start, precision)))
        else:
            items.append(("Reason not of childbearing potential", reason))
        items.append(("Currently breastfeeding", yes_no(False)))

        for item, response in items:
            reproductive_status.append({
                **subject_keys(ctx),
                "VISIT_TYPE": "SCREENING",
                "VISIT_DATE": screening,
                "ITEM": item,
                "RESPONSE": maybe_missing(response),
            })

        if cbp:                                                                 # Urine test before every dose
            for visit_name, _, date in ctx["ATTENDED"]:
                if visit_name in DOSING_VISITS:
                    reproductive_status.append({
                        **subject_keys(ctx),
                        "VISIT_TYPE": visit_name,
                        "VISIT_DATE": date.date(),
                        "ITEM": "Urine pregnancy test",
                        "RESPONSE": maybe_missing(entry_variant("Negative", ["Neg", "negative", "NEG"])),
                    })

# Function to create the physical examinations (full at screening, brief at follow-up) and the height
def generate_physical_exam():

    for ctx in subject_context:
        sex = ctx["SEX"]
        if sex in FEMALE_SEXES:
            height = random.normalvariate(163, 7)
        elif sex in ("Male", "male", "Man", "man"):
            height = random.normalvariate(176, 7)
        else:
            height = random.normalvariate(170, 9)

        screening = ctx["SCREEN_DATE"]
        physical_exam.append({
            **subject_keys(ctx),
            "VISIT_TYPE": "SCREENING",
            "EXAM_DATE": screening.date(),
            "EXAM_ITEM": "Height",
            "RESULT": maybe_missing(round(height)),
            "UNIT": "cm",
            "FINDING": None,
            "CLIN_SIGNIFICANT": None,
        })

        # Screening: every body system
        screening_findings = {}
        for system, (rate, findings) in PE_SYSTEMS.items():
            roll = random.random()
            finding = random.choice(findings)
            significant_roll = random.random()
            if system == "Abdomen" and ctx["CIRRHOSIS"]:
                rate = rate * 2                                                 # Hepatomegaly and splenomegaly are commoner in cirrhosis
            abnormal = roll < rate
            if abnormal:
                screening_findings[system] = finding
            physical_exam.append({
                **subject_keys(ctx),
                "VISIT_TYPE": "SCREENING",
                "EXAM_DATE": screening.date(),
                "EXAM_ITEM": system,
                "RESULT": maybe_missing(entry_variant("Abnormal", ["ABN", "abnormal"]) if abnormal else "Normal"),
                "UNIT": None,
                "FINDING": finding if abnormal else None,
                "CLIN_SIGNIFICANT": yes_no(significant_roll < 0.03) if abnormal else None,
            })

        # Follow-up: a brief examination, if the visit was attended
        follow_up = [date for name, _, date in ctx["ATTENDED"] if name == "FOLLOW-UP"]
        for system in BRIEF_PE_SYSTEMS:
            persist_roll = random.random()
            if not follow_up:
                continue
            abnormal = system in screening_findings and persist_roll < PE_PERSIST_RATE
            physical_exam.append({
                **subject_keys(ctx),
                "VISIT_TYPE": "FOLLOW-UP",
                "EXAM_DATE": follow_up[0].date(),
                "EXAM_ITEM": system,
                "RESULT": maybe_missing(entry_variant("Abnormal", ["ABN", "abnormal"]) if abnormal else "Normal"),
                "UNIT": None,
                "FINDING": screening_findings[system] if abnormal else None,
                "CLIN_SIGNIFICANT": yes_no(False) if abnormal else None,
            })

# Function to create 12-lead ECGs at screening and Week 12
def generate_ecg():

    for ctx in subject_context:
        attended = {name: date for name, _, date in ctx["ATTENDED"]}
        for visit_name in ECG_VISITS:
            heart_rate = round(random.normalvariate(70, 10))
            qtcf = round(random.normalvariate(410, 18))
            pr = round(random.normalvariate(160, 22))
            qrs = round(random.normalvariate(95, 10))
            time = random_time(7 * 60 + 30, 11 * 60)
            abnormal_roll = random.random()
            other_finding = random.choice(ECG_FINDINGS)

            if visit_name not in attended:
                continue

            rr = round(60000 / heart_rate)
            qt = round(qtcf * (rr / 1000) ** (1 / 3))                           # QT from QTcF with Fridericia's formula
            values = {"HR": heart_rate, "RR": rr, "PR": pr, "QRS": qrs, "QT": qt, "QTCF": qtcf}

            # The interpretation agrees with the measurements
            if heart_rate < 55:
                finding = "Sinus bradycardia"
            elif pr > 200:
                finding = "First degree AV block"
            elif abnormal_roll < ECG_ABNORMAL_RATE:
                finding = other_finding
            else:
                finding = None

            for code, (name, unit) in ECG_PARAMETERS.items():
                ecg_tracings.append({
                    **subject_keys(ctx),
                    "VISIT_TYPE": visit_name,
                    "ECG_DATE": attended[visit_name].date(),
                    "ECG_TIME": time,
                    "POSITION": "Supine",
                    "PARAMETER": name,
                    "RESULT": maybe_missing(values[code]),
                    "UNIT": unit,
                })
            ecg_tracings.append({
                **subject_keys(ctx),
                "VISIT_TYPE": visit_name,
                "ECG_DATE": attended[visit_name].date(),
                "ECG_TIME": time,
                "POSITION": "Supine",
                "PARAMETER": "Overall interpretation",
                "RESULT": "Abnormal, not clinically significant: " + finding if finding else "Normal",
                "UNIT": None,
            })

# Function to create the investigator's review of out-of-range results and plan the unscheduled repeat tests
def generate_lab_review():

    for ctx in subject_context:
        attended_dates = [date for _, _, date in ctx["ATTENDED"]]

        # Groups the out-of-range results by visit
        by_visit = {}
        for lab in ctx["LABS"]:
            if lab["VALUE"] < lab["LOWER"] or lab["VALUE"] > lab["UPPER"]:
                by_visit.setdefault((lab["VISIT_TYPE"], lab["DATE"]), []).append(lab)

        for (visit_name, visit_date), out_of_range in by_visit.items():
            repeat_delay = random.randint(3, 10)
            repeat_date = visit_date + timedelta(days=repeat_delay)
            later_visits = [date for date in attended_dates if date > visit_date]
            feasible = bool(later_visits) and repeat_date < min(later_visits)  # Must happen before the next visit

            repeated_tests = []
            for lab in out_of_range:
                significant = random.random() < CLIN_SIG_RATE
                repeat_roll = random.random()
                review_date = visit_date + timedelta(days=random.randint(2, 14))
                initials = random.choice(SITE_STAFF[ctx["SITE_ID"]])
                repeat = (significant or repeat_roll < REPEAT_RATE) and feasible
                reviewed = lab["REPORTED"] is not None                          # A result that was not reported cannot be reviewed

                row = {
                    **subject_keys(ctx),
                    "VISIT_TYPE": visit_name,
                    "VISIT_DATE": visit_date.date(),
                    "TEST": lab["TEST"],
                    "CLIN_SIGNIFICANT": yes_no(significant),
                    "REPEAT_REQUIRED": yes_no(repeat),
                    "INVESTIGATOR_INITIALS": initials,
                    "REVIEW_DATE": entry_date(review_date),
                }
                if reviewed:
                    lab_abnormality_review.append(row)
                if repeat:
                    repeated_tests.append((lab, reviewed))

            # Every planned repeat is drawn; a repeat is kept (EMIT) only if the original result was reviewed
            if repeated_tests:
                tests = {}
                for lab, reviewed in repeated_tests:
                    value = round(treatment_effect(
                        test=lab["TEST"],
                        baseline=ctx["BASELINE_LABS"][lab["TEST"]],
                        week=max((lab["OFFSET"] + repeat_delay) / 7, 0),
                        response_profile=ctx["RESPONSE"],
                        treatment=ctx["TREATMENT"],
                    ), 1)
                    tests[lab["TEST"]] = {"VALUE": value, "EMIT": reviewed}
                ctx["UNSCHEDULED"].append({
                    "DATE": repeat_date,
                    "REPEAT_OF": visit_name,
                    "TESTS": tests,
                    "EMIT": any(t["EMIT"] for t in tests.values()),
                })

# Function to give every blood collection an accession number, a time and its tubes
def plan_lab_collections():

    used_accessions = set()

    def add_collection(person, visit_name, date, tubes, emit, kind):
        collection = {
            "PERSON": person,
            "VISIT_TYPE": visit_name,
            "DATE": date,
            "KIND": kind,
            "EMIT": emit,
            "ACCESSION": "A" + unique_number(used_accessions, 8),
            "TIME": random_time(7 * 60 + 30, 11 * 60 + 30),
            "LATE": random.random() < LATE_SHIPMENT_RATE,
            "SHIP_DELAY": random.randint(3, 6),
            "SHIP_NEXT_DAY": random.random() < 0.30,
            "TRANSIT_DAYS": random.choice([1, 1, 1, 2]),
            "TUBES": [],
        }
        for tube, emit_tube in tubes:
            description, specimen, volume, conditions = TUBES[tube]
            collection["TUBES"].append({
                "TUBE": tube,
                "VOLUME": round(min(random.normalvariate(volume - 0.1, 0.25), volume + 0.3), 1),
                "CONDITION": weighted_choice(conditions),
                "EMIT": emit_tube,
            })
        lab_collections.append(collection)
        return collection

    for ctx in subject_context:
        events = [(date, name, "scheduled", None) for name, _, date in ctx["ATTENDED"]]
        events += [(u["DATE"], "UNSCHEDULED", "unscheduled", u) for u in ctx["UNSCHEDULED"]]
        for date, visit_name, kind, unscheduled in sorted(events, key=lambda e: e[0]):
            if kind == "scheduled":
                tubes = ["SST", "EDTA"] + (["CIT", "SST2"] if visit_name == "SCREENING" else [])
                collection = add_collection(ctx, visit_name, date, [(t, True) for t in tubes], True, kind)
                if visit_name == "SCREENING":
                    ctx["SCREEN_COLLECTION"] = collection
            else:
                tests = unscheduled["TESTS"]
                serum = [t for t in ("ALT", "AST", "CRP") if t in tests]
                tubes = []
                if serum:
                    tubes.append(("SST", any(tests[t]["EMIT"] for t in serum)))
                if "HGB" in tests:
                    tubes.append(("EDTA", tests["HGB"]["EMIT"]))
                collection = add_collection(ctx, visit_name, date, tubes, unscheduled["EMIT"], kind)
                unscheduled["COLLECTION"] = collection

    for sf in screen_failures:
        sf["SCREEN_COLLECTION"] = add_collection(sf, "SCREENING", sf["SCREEN_DATE"],
                                                 [(t, True) for t in ("SST", "EDTA", "CIT", "SST2")],
                                                 True, "screen failure")

# Function to create one row of the laboratory vendor transfer
def lab_vendor_row(person, collection, code, value):
    if code in LABS:
        name, low, high, unit = LABS[code]
        panel = "HEMATOLOGY" if code == "HGB" else "CHEMISTRY"
        tube = "EDTA" if code == "HGB" else "SST"
    elif code in EXTRA_LABS:
        name, panel, _, unit, low, high = EXTRA_LABS[code]
        tube = {"HEMATOLOGY": "EDTA", "COAGULATION": "CIT"}.get(panel, "SST")
    else:
        name, panel, _, unit = QUALITATIVE_LABS[code]
        low, high = None, None
        tube = "SST2"

    result = maybe_missing(value)
    unit_entered = entry_variant(unit, [unit.lower(), unit.upper()]) if unit else None

    flag = None
    if isinstance(result, (int, float)) and low is not None:
        flag = "H" if result > high else ("L" if result < low else None)
    elif result in ("Positive", "Reactive"):
        flag = "A"

    comment = None
    if result is None:                                                          # Explains a missing result
        conditions = [t["CONDITION"] for t in collection["TUBES"] if t["TUBE"] == tube]
        if conditions and conditions[0] != "Acceptable":
            comment = f"Specimen {conditions[0].lower()}; test not performed"
        else:
            comment = "Insufficient sample volume"

    return {
        **subject_keys(person),
        "VISIT_TYPE": collection["VISIT_TYPE"],
        "COLLECTION_DATE": collection["DATE"].date(),
        "COLLECTION_TIME": collection["TIME"],
        "ACCESSION_NUMBER": collection["ACCESSION"],
        "PANEL": panel,
        "TEST_CODE": code,
        "TEST_NAME": name,
        "RESULT": result,
        "UNIT": unit_entered,
        "REF_LOW": low,
        "REF_HIGH": high,
        "FLAG": flag,
        "COMMENT": comment,
    }

# Function to create the laboratory vendor transfer: screening extras, unscheduled repeats and screen failures
def generate_lab_vendor_transfer():

    for ctx in subject_context:
        collection = ctx["SCREEN_COLLECTION"]
        for code, value in ctx["SCREEN_CHEM"].items():
            lab_vendor_transfer.append(lab_vendor_row(ctx, collection, code, value))
        for code, value in ctx["VIROLOGY"].items():
            lab_vendor_transfer.append(lab_vendor_row(ctx, collection, code, value))
        if ctx["CBP"]:
            lab_vendor_transfer.append(lab_vendor_row(ctx, collection, "HCGS", "Negative"))

        for unscheduled in ctx["UNSCHEDULED"]:
            for code, test in unscheduled["TESTS"].items():
                row = lab_vendor_row(ctx, unscheduled["COLLECTION"], code, test["VALUE"])
                if test["EMIT"]:
                    lab_vendor_transfer.append(row)

    for sf in screen_failures:
        collection = sf["SCREEN_COLLECTION"]
        for code, value in {**sf["CORE_LABS"], **sf["SCREEN_CHEM"], **sf["VIROLOGY"]}.items():
            lab_vendor_transfer.append(lab_vendor_row(sf, collection, code, value))

# Function to create the sample tracking file: every tube collected, shipped and received
def generate_sample_tracking():

    for collection in lab_collections:
        shipped = collection["DATE"] + timedelta(days=1 if collection["SHIP_NEXT_DAY"] else 0)
        if collection["LATE"]:
            shipped = collection["DATE"] + timedelta(days=collection["SHIP_DELAY"])
        received = shipped + timedelta(days=collection["TRANSIT_DAYS"])

        kept = [tube for tube in collection["TUBES"] if tube["EMIT"]]
        for tube in collection["TUBES"]:
            description, specimen, _, _ = TUBES[tube["TUBE"]]
            row = {
                **subject_keys(collection["PERSON"]),
                "VISIT_TYPE": collection["VISIT_TYPE"],
                "ACCESSION_NUMBER": collection["ACCESSION"],
                "TUBE_ID": None,
                "TUBE_TYPE": description,
                "SPECIMEN_TYPE": specimen,
                "VOLUME_ML": maybe_missing(tube["VOLUME"]),
                "COLLECTION_DATE": collection["DATE"].date(),
                "COLLECTION_TIME": collection["TIME"],
                "SHIPPED_DATE": shipped.date(),
                "RECEIVED_DATE": received.date(),
                "CONDITION_ON_RECEIPT": tube["CONDITION"],
            }
            if collection["EMIT"] and tube["EMIT"]:
                row["TUBE_ID"] = f"{collection['ACCESSION']}-{kept.index(tube) + 1:02d}"
                sample_tracking.append(row)

# Function to create the follow-up details for each adverse event (relationship, action, treatment, outcome, SAE criteria)
def generate_safety_event_details():

    for ctx in subject_context:
        last_dose = max(dose_dates(ctx))
        arm = ctx["TREATMENT"]["treatment"]
        relationship_options = AE_RELATIONSHIP["Placebo" if arm == "Placebo" else "active"]

        for number, ae in enumerate(sorted(ctx["AES"], key=lambda a: (a["START"], a["EVENT"])), start=1):
            ae["NUMBER"] = number
            relationship = weighted_choice(relationship_options)
            treatment_roll = random.random()
            er_roll = random.random()
            hospital_roll = random.random()
            reported_roll = random.random()

            # Treatment given for the event (a severe allergy is treated with prednisone, a prohibited medication)
            treatment = None
            if ae["EVENT"] == "Allergy" and ae["SEVERITY"] == "Severe":
                treatment = SEVERE_ALLERGY_TREATMENT
            elif ae["EVENT"] in AE_TREATMENTS and treatment_roll < AE_TREATMENTS[ae["EVENT"]][0]:
                treatment = AE_TREATMENTS[ae["EVENT"]][1]
            ae["TREATMENT"] = treatment

            # Emergency room visit for a severe allergy; hospitalisation for a serious event
            er_visit = ae["EVENT"] == "Allergy" and ae["SEVERITY"] == "Severe" and er_roll < 0.70
            hospitalised = ae["SERIOUS"] and hospital_roll < 0.80
            other_important = ae["SERIOUS"] and not hospitalised

            safety_event_details.append({
                **subject_keys(ctx),
                "REPORTED_EVENT": ae["EVENT"],
                "START_DATE": ae["START"].date(),
                "AE_NUMBER": number,
                "RELATIONSHIP": maybe_missing(relationship),
                "ACTION_TAKEN": "Not applicable" if ae["START"] >= last_dose else "Dose not changed",
                "TREATMENT_GIVEN": yes_no(treatment is not None),
                "TREATMENT_NAME": treatment[0] if treatment else None,
                "TREATMENT_DOSE": treatment[1] if treatment else None,
                "TREATMENT_UNIT": treatment[2] if treatment else None,
                "TREATMENT_FORM": treatment[3] if treatment else None,
                "TREATMENT_FREQUENCY": treatment[4] if treatment else None,
                "TREATMENT_ROUTE": treatment[5] if treatment else None,
                "TREATMENT_START": ae["START"].date() if treatment else None,
                "TREATMENT_END": ae["END"].date() if treatment else None,
                "OUTCOME": maybe_missing("Recovered/resolved"),
                "EVENT_OF_SPECIAL_INTEREST": yes_no(ae["EVENT"] == "Allergy"),
                "ER_VISIT": yes_no(er_visit),
                "ER_VISIT_DATE": ae["START"].date() if er_visit else None,
                "SAE_DEATH": yes_no(False) if ae["SERIOUS"] else None,
                "SAE_LIFE_THREATENING": yes_no(False) if ae["SERIOUS"] else None,
                "SAE_HOSPITALISATION": yes_no(hospitalised) if ae["SERIOUS"] else None,
                "SAE_DISABILITY": yes_no(False) if ae["SERIOUS"] else None,
                "SAE_CONGENITAL_ANOMALY": yes_no(False) if ae["SERIOUS"] else None,
                "SAE_OTHER_IMPORTANT": yes_no(other_important) if ae["SERIOUS"] else None,
                "ADMISSION_DATE": ae["START"].date() if hospitalised else None,
                "DISCHARGE_DATE": ae["END"].date() if hospitalised else None,
                "REPORTED_WITHIN_24H": yes_no(reported_roll < 0.95) if ae["SERIOUS"] else None,
            })

# Function to create the disease-related events recorded instead of adverse events (protocol section 7.3.5)
def generate_liver_symptom_log():

    for ctx in subject_context:
        first_dose = min(dose_dates(ctx))
        last_contact = last_contact_date(ctx)
        span = (last_contact - first_dose).days

        for event, settings in LIVER_EVENTS.items():
            rate = settings["cirrhosis_rate"] if ctx["CIRRHOSIS"] else settings["rate"]
            if event == "Pruritus" and ctx["AETIOLOGY"] == "Primary biliary cholangitis":
                rate += PBC_PRURITUS_RATE
            roll = random.random()
            start = first_dose + timedelta(days=random.randint(0, max(span - 1, 0)))
            end = start + timedelta(days=random.randint(3, 60))
            severity = "Moderate" if random.random() < 0.25 else "Mild"
            grade = "Grade 2" if random.random() < 0.20 else "Grade 1"
            treatment_roll = random.random()

            if roll >= rate:
                continue

            ongoing = end >= last_contact                                       # Still present at the last contact
            treatment = None
            if settings["treatment"] and treatment_roll < settings["treatment"][0]:
                treatment = settings["treatment"][1]

            liver_symptom_log.append({
                **subject_keys(ctx),
                "EVENT": event,
                "START_DATE": entry_date(start),
                "END_DATE": None if ongoing else entry_date(end),
                "ONGOING": yes_no(ongoing),
                "SEVERITY": maybe_missing(severity),
                "ASCITES_GRADE": grade if event == "Ascites" else None,
                "MEDICATION_STARTED": yes_no(treatment is not None),
                "MEDICATION_NAME": treatment[0] if treatment else None,
                "MEDICATION_DOSE": treatment[1] if treatment else None,
                "MEDICATION_UNIT": treatment[2] if treatment else None,
                "MEDICATION_FORM": treatment[3] if treatment else None,
                "MEDICATION_FREQUENCY": treatment[4] if treatment else None,
                "MEDICATION_ROUTE": treatment[5] if treatment else None,
            })

# Function to create the deviations found by the site monitor (other than missed visits)
def generate_monitoring_findings():

    rows = []

    def add(person, visit_name, date, description, action, emit=True):
        identified = date + timedelta(days=random.randint(7, 60))
        if emit:
            rows.append({
                **subject_keys(person),
                "DEVIATION_TYPE": "Other deviation",
                "VISIT_TYPE": visit_name,
                "DEVIATION_DATE": date.date(),
                "DESCRIPTION": description,
                "ACTION_TAKEN": action,
                "IDENTIFIED_DATE": identified.date(),
            })

    for ctx in subject_context:
        consent_roll = random.random()
        if consent_roll < OUTDATED_CONSENT_RATE:
            add(ctx, "SCREENING", ctx["SCREEN_DATE"], "Informed consent signed on a superseded version of the form",
                "Participant re-consented on the current version")

        for name, _, date in ctx["ATTENDED"]:
            dose_roll = random.random()
            if name in DOSING_VISITS and dose_roll < DOSE_BEFORE_SAMPLE_RATE:
                add(ctx, name, date, "Study intervention given before the pre-dose laboratory sample was collected",
                    "Site staff retrained on visit procedures")

        for ae in ctx["AES"]:
            if ae.get("TREATMENT") == SEVERE_ALLERGY_TREATMENT:
                add(ctx, None, ae["START"], "Prohibited medication (prednisone, a systemic corticosteroid) given to "
                    f"treat adverse event {ae['NUMBER']}", "Sponsor medical monitor informed")

    for collection in lab_collections:
        if collection["LATE"]:
            add(collection["PERSON"], collection["VISIT_TYPE"], collection["DATE"],
                f"Laboratory samples (accession {collection['ACCESSION']}) shipped {collection['SHIP_DELAY']} days "
                "after collection", "Site reminded of the shipping requirements in the laboratory manual",
                emit=collection["EMIT"])

    rows.sort(key=lambda row: (row["SUBJECT_NUM"], row["DEVIATION_DATE"]))
    monitoring_findings.extend(rows)

# Function to create the end-of-study form
def generate_study_exit():

    for ctx in subject_context:
        attended = [name for name, _, _ in ctx["ATTENDED"]]
        study_exit.append({
            **subject_keys(ctx),
            "COMPLETION_STATUS": "Completed",
            "COMPLETION_DATE": entry_date(last_contact_date(ctx)),
            "DISCONTINUATION_REASON": None,
            "LAST_DOSE_DATE": entry_date(max(dose_dates(ctx))),
            "FOLLOWUP_COMPLETED": yes_no("FOLLOW-UP" in attended),
            "VITAL_STATUS": "Alive",
        })

# Function to export a list of records as a CSV file, with its column headers even when the list is empty
def write_csv(rows, file_name, columns):
    pd.DataFrame(rows, columns=columns).to_csv(output / file_name, index=False)

# Function to export every file
def export_data():

    # The 10 version 3 files, written exactly as before
    (pd.DataFrame(study_metadata).to_csv(output / "study_metadata.csv", index=False))
    (pd.DataFrame(subjects).to_csv(output / "subjects.csv", index=False))
    (pd.DataFrame(exposure).to_csv(output / "exposure.csv", index=False))
    (pd.DataFrame(medical_history).to_csv(output / "medical_history.csv", index=False))
    (pd.DataFrame(concom_med).to_csv(output / "concom_med.csv", index=False))
    (pd.DataFrame(protocol_deviations).to_csv(output / "deviations.csv", index=False))
    (pd.DataFrame(visits).to_csv(output / "visits.csv", index=False))
    (pd.DataFrame(labs).to_csv(output / "labs.csv", index=False))
    (pd.DataFrame(vitals).to_csv(output / "vitals.csv", index=False))
    (pd.DataFrame(adverse_events).to_csv(output / "ae.csv", index=False))

    # The 16 version 4 files
    keys = ["SUBJECT_NUM", "SUBJECT_ID", "SITE_ID"]
    write_csv(screening_log, "screening_log.csv", keys + [
        "SCREENING_DATE", "CONSENT_OBTAINED", "CONSENT_DATE", "CONSENT_BY", "ELIGIBILITY_DATE", "SCREENING_OUTCOME",
        "AGE", "SEX", "RACE", "ETHNICITY"])
    write_csv(eligibility_checklist, "eligibility_checklist.csv", keys + [
        "ASSESSMENT_DATE", "CRITERION_TYPE", "CRITERION_NO", "CRITERION_TEXT", "RESPONSE", "COMMENT"])
    write_csv(iwrs_transactions, "iwrs_transactions.csv", ["TRANSACTION_ID"] + keys + [
        "TRANSACTION_TYPE", "TRANSACTION_DATE", "VISIT_TYPE", "RAND_NUMBER", "KIT_NUMBER"])
    write_csv(drug_administration, "drug_administration.csv", keys + [
        "VISIT_TYPE", "STATUS", "DATE_GIVEN", "KIT_NUMBER", "TABLETS_DISPENSED", "TABLETS_RETURNED",
        "REASON_NOT_GIVEN", "COMMENT"])
    write_csv(hepatology_history, "hepatology_history.csv", keys + [
        "ASSESSMENT_DATE", "CLD_AETIOLOGY", "DIAGNOSIS_DATE", "DIAGNOSIS_METHOD", "BIOPSY_DATE", "FIBROSIS_STAGE",
        "STEATOSIS_GRADE", "ELASTOGRAPHY_DATE", "LIVER_STIFFNESS_KPA", "CIRRHOSIS", "CHILD_PUGH_SCORE",
        "CHILD_PUGH_CLASS"])
    write_csv(social_history, "social_history.csv", keys + [
        "ASSESSMENT_DATE", "TOBACCO_USE", "TOBACCO_PRODUCT", "CIGARETTES_PER_DAY", "TOBACCO_START", "TOBACCO_STOP",
        "ALCOHOL_USE", "ALCOHOL_UNITS_PER_WEEK", "ALCOHOL_STOP", "CAFFEINE_CUPS_PER_DAY", "RECREATIONAL_DRUGS",
        "EDUCATION", "EMPLOYMENT"])
    write_csv(reproductive_status, "reproductive_status.csv", keys + [
        "VISIT_TYPE", "VISIT_DATE", "ITEM", "RESPONSE"])
    write_csv(physical_exam, "physical_exam.csv", keys + [
        "VISIT_TYPE", "EXAM_DATE", "EXAM_ITEM", "RESULT", "UNIT", "FINDING", "CLIN_SIGNIFICANT"])
    write_csv(ecg_tracings, "ecg_tracings.csv", keys + [
        "VISIT_TYPE", "ECG_DATE", "ECG_TIME", "POSITION", "PARAMETER", "RESULT", "UNIT"])
    write_csv(lab_abnormality_review, "lab_abnormality_review.csv", keys + [
        "VISIT_TYPE", "VISIT_DATE", "TEST", "CLIN_SIGNIFICANT", "REPEAT_REQUIRED", "INVESTIGATOR_INITIALS",
        "REVIEW_DATE"])
    write_csv(lab_vendor_transfer, "lab_vendor_transfer.csv", keys + [
        "VISIT_TYPE", "COLLECTION_DATE", "COLLECTION_TIME", "ACCESSION_NUMBER", "PANEL", "TEST_CODE", "TEST_NAME",
        "RESULT", "UNIT", "REF_LOW", "REF_HIGH", "FLAG", "COMMENT"])
    write_csv(sample_tracking, "sample_tracking.csv", keys + [
        "VISIT_TYPE", "ACCESSION_NUMBER", "TUBE_ID", "TUBE_TYPE", "SPECIMEN_TYPE", "VOLUME_ML", "COLLECTION_DATE",
        "COLLECTION_TIME", "SHIPPED_DATE", "RECEIVED_DATE", "CONDITION_ON_RECEIPT"])
    write_csv(safety_event_details, "safety_event_details.csv", keys + [
        "REPORTED_EVENT", "START_DATE", "AE_NUMBER", "RELATIONSHIP", "ACTION_TAKEN", "TREATMENT_GIVEN",
        "TREATMENT_NAME", "TREATMENT_DOSE", "TREATMENT_UNIT", "TREATMENT_FORM", "TREATMENT_FREQUENCY",
        "TREATMENT_ROUTE", "TREATMENT_START", "TREATMENT_END", "OUTCOME", "EVENT_OF_SPECIAL_INTEREST", "ER_VISIT",
        "ER_VISIT_DATE", "SAE_DEATH", "SAE_LIFE_THREATENING", "SAE_HOSPITALISATION", "SAE_DISABILITY",
        "SAE_CONGENITAL_ANOMALY", "SAE_OTHER_IMPORTANT", "ADMISSION_DATE", "DISCHARGE_DATE", "REPORTED_WITHIN_24H"])
    write_csv(liver_symptom_log, "liver_symptom_log.csv", keys + [
        "EVENT", "START_DATE", "END_DATE", "ONGOING", "SEVERITY", "ASCITES_GRADE", "MEDICATION_STARTED",
        "MEDICATION_NAME", "MEDICATION_DOSE", "MEDICATION_UNIT", "MEDICATION_FORM", "MEDICATION_FREQUENCY",
        "MEDICATION_ROUTE"])
    write_csv(monitoring_findings, "monitoring_findings.csv", keys + [
        "DEVIATION_TYPE", "VISIT_TYPE", "DEVIATION_DATE", "DESCRIPTION", "ACTION_TAKEN", "IDENTIFIED_DATE"])
    write_csv(study_exit, "study_exit.csv", keys + [
        "COMPLETION_STATUS", "COMPLETION_DATE", "DISCONTINUATION_REASON", "LAST_DOSE_DATE", "FOLLOWUP_COMPLETED",
        "VITAL_STATUS"])

# Calling functions to generate study data. The order matters: each step uses what the earlier steps created.
generate_data()                                                                 # Phase 1: the version 3 data
generate_screening()                                                            # Phase 2: the version 4 data
generate_dosing()
generate_hepatology_history()
generate_social_history()
generate_reproductive_status()
generate_physical_exam()
generate_ecg()
generate_lab_review()
plan_lab_collections()
generate_lab_vendor_transfer()
generate_sample_tracking()
generate_safety_event_details()
generate_liver_symptom_log()
generate_monitoring_findings()
generate_study_exit()
export_data()
print(f"Clinical trial data generated: 26 CSV files in the '{OUTPUT_DIR}' folder.")
