# ADaM define.xml

This folder holds the define.xml for the 8 ADaM datasets, written to **Define-XML v2.1** with Pinnacle 21 Community, and the Analysis Data Reviewer's Guide.

| File | Content |
|---|---|
| [`define.xml`](define.xml) | The data definition file |
| [`define2-1-0.xsl`](define2-1-0.xsl) | Stylesheet. Keep it next to define.xml so that the file opens as a readable page in a browser |
| [`LORNA-ADaM-define-spec.xlsx`](LORNA-ADaM-define-spec.xlsx) | The Excel specification define.xml is generated from. Edit this, not the XML |
| [`ADRG.pdf`](ADRG.pdf) | Analysis Data Reviewer's Guide: derivations, analysis considerations and the explanation of every validation message. define.xml links to it, so the file must sit in the same folder |
| [`LORNA-Trial-Protocol-v1.1.pdf`](LORNA-Trial-Protocol-v1.1.pdf) | Copy of the protocol ([`docs/LORNA-Trial-Protocol-v1.1.pdf`](../../docs/LORNA-Trial-Protocol-v1.1.pdf)), whose Section 8 is the SAP. define.xml links to it, so the file must sit in the same folder |

To view define.xml, open it in a browser. Some browsers block local stylesheets; if the page is blank, open it in Firefox or serve the folder with a local web server.

## Contents

| Section | What it describes |
|---|---|
| Standards | ADaMIG v1.3, CDISC SDTM controlled terminology 2025-09-26 and ADaM controlled terminology 2026-03-27 |
| Datasets | Class, structure, key variables and location of each of the 8 datasets |
| Variables | Label, type, length, display format, codelist, origin, source and method for all 264 variables |
| Value-level metadata | AVAL for each PARAMCD in ADEX, ADLB and ADVS, and CRIT1 to CRIT3 and their flags for each laboratory parameter (9 value lists, 14 where clauses) |
| Codelists | 40 codelists: CDISC terms with their NCI codes, plus sponsor lists for treatments, age groups, analysis visits, parameters, severity, causality groups, deviation categories and the customised query |
| External dictionaries | MedDRA 26.0 (ADAE and ADMH) and ATC 2023 (ADCM class) |
| Methods | 65 derivations, from the population flags and treatment dates in ADSL to baseline, change from baseline, ANL01FL, the analysis criteria, treatment emergence and the occurrence flags |
| Comments | 6 comments: missing AE, CM and MH dates, the scheduled dates in ADDV, the empty DCSREAS and the per-protocol rule |
| Documents | Links to the ADRG and the protocol |

### Origins

| Origin | Used for | Variables and value-level items |
|---|---|---|
| Predecessor | Variables copied unchanged from SDTM or from ADSL, with the source variable named | 169 |
| Derived | Variables computed in SAS, each with a method | 98 |
| Assigned | Fixed values: PARAMCD, PARAM, PARAMN and PARCAT1, ADURU = DAYS and the CRITy texts | 18 |

AVAL in ADEX and the CRITy variables in ADLB take their origin from the value-level metadata, because it differs by parameter.

## How it was made

1. The spec was written by hand in the Pinnacle 21 Community Excel layout (Define, Datasets, Variables, ValueLevel, Codelists, Dictionaries, Methods, Comments and Documents tabs), working from the SAP, before the datasets were programmed.
2. **Generate Define** created define.xml (v2.1) from the spec.
3. define.xml was validated together with the datasets: the validator reported **no define.xml findings**. See [`../validation/`](../validation/).
