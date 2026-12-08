/* Creating the ADSL dataset */

/* Making the structure of the ADSL table and mapping some elements */
data adsl1;
	retain STUDYID USUBJID SUBJID SITEID AGE AGEU SEX RACE ETHNIC AGEGR1 AGEGR1N 
		ARM ACTARM TRT01P TRT01PN TRT01A TRT01AN;
	set sdtm.dm;
	length AGEGR1 $4;
	
	if AGE=. then
		do;
			AGEGR1="";
			AGEGR1N=.;
		end;
	else if AGE<65 then
		do;
			AGEGR1="<65";
			AGEGR1N=1;
		end;
	else if AGE>=65 then
		do;
			AGEGR1=">=65";
			AGEGR1N=2;
		end;

	if ARM="DRUG A" then
		do;
			TRT01P="Drug A 200 mg";
			TRT01PN=1;
		end;
	else if ARM="DRUG B" then
		do;
			TRT01P="Drug B 300 mg";
			TRT01PN=2;
		end;
	else if ARM="PLACEBO" then
		do;
			TRT01P="Placebo";
			TRT01PN=3;
		end;

	if ACTARM="DRUG A" then
		do;
			TRT01A="Drug A 200 mg";
			TRT01AN=1;
		end;
	else if ACTARM="DRUG B" then
		do;
			TRT01A="Drug B 300 mg";
			TRT01AN=2;
		end;
	else if ACTARM="PLACEBO" then
		do;
			TRT01A="Placebo";
			TRT01AN=3;
		end;
	keep STUDYID USUBJID SUBJID SITEID AGE AGEU SEX RACE ETHNIC AGEGR1 AGEGR1N ARM 
		ACTARM TRT01P TRT01PN TRT01A TRT01AN;
run;

/* Creating a first/last exposure date table */
proc sql;
	create table ex as
	select USUBJID,
		   min(input(EXSTDTC, yymmdd10.)) as TRTSDT format=date9.,
		   max(input(EXENDTC, yymmdd10.)) as TRTEDT format=date9., 
		   count(*) as NEX
	from sdtm.ex
	group by USUBJID;
quit;

/* Creating a disposition date table */
proc sql;
	create table ds as
	select USUBJID,
		   max(case when DSDECOD="RANDOMIZED" then 
			   input(DSSTDTC, yymmdd10.)
			   end) as RANDDT format=date9.,
		   max(case when DSCAT="DISPOSITION EVENT" then
		   	   input(DSSTDTC, yymmdd10.)
		   	   end) as EOSDT format=date9.
	from sdtm.ds
	group by USUBJID;
quit;

/* Creating a deviation table */
proc sql;
	create table dv as
	select USUBJID,
		   count(*) as NDV
	from sdtm.dv
	where DVSCAT="IMPORTANT"
	group by USUBJID;
quit;

/* Creating a medical background table */
proc sql;
	create table mh as
	select USUBJID,
		   max(case when MHTERM="HYPERTENSION" then 
			   "HYPERTENSION"
		   end) as HTN,
		   max(case when MHTERM="TYPE 2 DIABETES" then 
			   "TYPE 2 DIABETES"
		   end) as T2DM,
		   max(case when MHTERM="HYPERLIPIDEMIA" then 
			   "HYPERLIPIDEMIA"
		   end) as HLI,
		   max(case when MHTERM="STROKE" then 
			   "STROKE"
		   end) as STROKE
	from sdtm.mh
	group by USUBJID;
quit;

/* Adding the exposure, disposition, deviation, and medical background data to the ADSL table */
proc sql;
	create table adsl2 as
	select a.*,
		   e.TRTSDT, e.TRTEDT, e.NEX,
		   d.RANDDT, d.EOSDT,
		   v.NDV,
		   m.HTN, m.T2DM, m.HLI, m.STROKE
	from adsl1 as a
	left join ex as e
	on a.USUBJID=e.USUBJID
	left join ds as d
	on a.USUBJID=d.USUBJID
	left join dv as v
	on a.USUBJID=v.USUBJID
	left join mh as m
	on a.USUBJID=m.USUBJID;
quit;

/* Creating the final ADSL table */
data final.adsl;
	retain STUDYID USUBJID SUBJID SITEID AGE AGEU AGEGR1 AGEGR1N SEX RACE ETHNIC ARM 
		ACTARM TRT01P TRT01PN TRT01A TRT01AN TRTSDT TRTEDT TRTDURD RANDDT ITTFL
		SAFFL FASFL PPROTFL EOSSTT EOSDT DCSREAS HTNFL T2DMFL HLIPFL STROKEFL;
	set adsl2;
	label STUDYID="Study Identifier"
		  USUBJID="Unique Subject Identifier"
		  SUBJID="Subject Identifier for the Study"
		  SITEID="Study Site Identifier"
		  AGE="Age"
		  AGEU="Age Units"
		  AGEGR1="Pooled Age Group 1"
		  AGEGR1N="Pooled Age Group 1 (N)"
		  SEX="Sex"
		  RACE="Race"
		  ETHNIC="Ethnicity"
		  ARM="Description of Planned Arm"
		  ACTARM="Description of Actual Arm"
		  TRT01P="Planned Treatment for Period 01"
		  TRT01PN="Planned Treatment for Period 01 (N)"
		  TRT01A="Actual Treatment for Period 01"
		  TRT01AN="Actual Treatment for Period 01 (N)"
		  TRTSDT="Date of First Exposure to Treatment"
		  TRTEDT="Date of Last Exposure to Treatment"
		  TRTDURD="Total Treatment Duration (Days)"
		  RANDDT="Date of Randomization"
		  ITTFL="Intent-To-Treat Population Flag"
		  SAFFL="Safety Population Flag"
		  FASFL="Full Analysis Set Population Flag"
		  PPROTFL="Per-Protocol Population Flag"
		  EOSSTT="End of Study Status"
		  EOSDT="End of Study Date"
		  DCSREAS="Reason for Discontinuation from Study"
		  HTNFL="History of Hypertension Flag"
		  T2DMFL="History of Type 2 Diabetes Flag"
		  HLIPFL="History of Hyperlipidemia Flag"
		  STROKEFL="History of Stroke Flag";
	
	TRTDURD=TRTEDT-TRTSDT+1;
	EOSSTT="COMPLETED";
	
	if EOSSTT="COMPLETED" then
		DCSREAS="";

	if RANDDT ne . then
		ITTFL="Y";
	else
		ITTFL="N";

	if NEX>=1 then
		SAFFL="Y";
	else
		SAFFL="N";

	if ITTFL="Y" and SAFFL="Y" then
		FASFL="Y";
	else
		FASFL="N";

	if FASFL="Y" and NEX=4 and NDV=. then
		PPROTFL="Y";
	else
		PPROTFL="N";

	if HTN ne "" then
		HTNFL="Y";
	else
		HTNFL="N";

	if T2DM ne "" then
		T2DMFL="Y";
	else
		T2DMFL="N";

	if HLI ne "" then
		HLIPFL="Y";
	else
		HLIPFL="N";

	if STROKE ne "" then
		STROKEFL="Y";
	else
		STROKEFL="N";
	keep STUDYID USUBJID SUBJID SITEID AGE AGEU AGEGR1 AGEGR1N SEX RACE ETHNIC ARM 
		ACTARM TRT01P TRT01PN TRT01A TRT01AN TRTSDT TRTEDT TRTDURD RANDDT ITTFL
		SAFFL FASFL PPROTFL EOSSTT EOSDT DCSREAS HTNFL T2DMFL HLIPFL STROKEFL;
run;