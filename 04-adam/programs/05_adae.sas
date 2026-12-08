/* Creating the ADAE dataset */
proc sql;
	create table adae as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01A, a.TRT01AN, a.TRTSDT, a.TRTEDT,
		   a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   e.AESEQ, e.AETERM, e.AELLT, e.AELLTCD, e.AEDECOD,
		   e.AEPTCD, e.AEHLT, e.AEHLTCD, e.AEHLGT, e.AEHLGTCD,
		   e.AEBODSYS, e.AEBDSYCD, e.AESOC, e.AESOCCD, e.AESEV,
		   e.AESER, e.AEACN, e.AEREL, e.AEOUT, e.TAETORD, e.EPOCH,
		   e.AESTDTC, e.AEENDTC, e.AESTDY, e.AEENDY
	from final.adsl as a
	right join sdtm.ae as e
	on a.USUBJID=e.USUBJID
	order by a.USUBJID, e.AESEQ;
quit;

data final.adae;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN AESEQ AETERM AELLT AELLTCD AEDECOD AEPTCD
		AEHLT AEHLTCD AEHLGT AEHLGTCD AEBODSYS AEBDSYCD AESOC AESOCCD AESEV
		AESER AEACN AEREL AEOUT TAETORD EPOCH AESTDTC AEENDTC AESTDY AEENDY
		ASTDT ASTDTF AENDT AENDTF ASTDY AENDY ADURN ADURU TRTEMFL ASEV ASEVN
		RELGR1 RELGR1N CQ01NAM;
	set adae;
	format ASTDT AENDT date9.;
	length ASEV $8 RELGR1 $11;
	TRTA=TRT01A;
	TRTAN=TRT01AN;
	ASTDT=input(AESTDTC, yymmdd10.);
	ASTDTF="";
	AENDT=input(AEENDTC, yymmdd10.);
	AENDTF="";
	ASTDY=ASTDT-TRTSDT+1;
	AENDY=AENDT-TRTSDT+1;
	ADURN=AENDT-ASTDT+1;
	ADURU="DAYS";
	
	if missing(ASTDT) or (TRTSDT<=ASTDT<=TRTEDT+28) then
		TRTEMFL="Y";
	else
		TRTEMFL="";
	
	if AESEV="MILD" then
		do;
			ASEV="MILD";
			ASEVN=1;
		end;
	else if AESEV="MODERATE" then
		do;
			ASEV="MODERATE";
			ASEVN=2;
		end;
	else if AESEV="SEVERE" then
		do;
			ASEV="SEVERE";
			ASEVN=3;
		end;
	
	if AEREL in ("DEFINITELY", "PROBABLY", "POSSIBLY RELATED") then
		do;
			RELGR1="RELATED";
			RELGR1N=1;
		end;
	else
		do;
			RELGR1="NOT RELATED";
			RELGR1N=2;
		end;
	
	if AEDECOD="Drug hypersensitivity" then
		CQ01NAM="HYPERSENSITIVITY";
	else
		CQ01NAM="";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN AESEQ AETERM AELLT AELLTCD AEDECOD AEPTCD
		AEHLT AEHLTCD AEHLGT AEHLGTCD AEBODSYS AEBDSYCD AESOC AESOCCD AESEV
		AESER AEACN AEREL AEOUT TAETORD EPOCH AESTDTC AEENDTC AESTDY AEENDY
		ASTDT ASTDTF AENDT AENDTF ASTDY AENDY ADURN ADURU TRTEMFL ASEV ASEVN
		RELGR1 RELGR1N CQ01NAM;
run;

proc sort out=final.adae data=final.adae;
	by USUBJID AEBODSYS AEDECOD ASTDT AESEQ;
run;

data final.adae;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN AESEQ AETERM AELLT AELLTCD AEDECOD AEPTCD
		AEHLT AEHLTCD AEHLGT AEHLGTCD AEBODSYS AEBDSYCD AESOC AESOCCD AESEV
		AESER AEACN AEREL AEOUT TAETORD EPOCH AESTDTC AEENDTC AESTDY AEENDY
		ASTDT ASTDTF AENDT AENDTF ASTDY AENDY ADURN ADURU TRTEMFL ASEV ASEVN
		RELGR1 RELGR1N AOCCFL AOCCSFL AOCCPFL CQ01NAM;
	set final.adae;
	by USUBJID AEBODSYS AEDECOD ASTDT AESEQ;
	
	if TRTEMFL="Y" and first.USUBJID then
		AOCCFL="Y";
	else
		AOCCFL="";
	
	if TRTEMFL="Y" and first.AEBODSYS then
		AOCCSFL="Y";
	else
		AOCCSFL="";
	
	if TRTEMFL="Y" and first.AEDECOD then
		AOCCPFL="Y";
	else
		AOCCPFL="";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN AESEQ AETERM AELLT AELLTCD AEDECOD AEPTCD
		AEHLT AEHLTCD AEHLGT AEHLGTCD AEBODSYS AEBDSYCD AESOC AESOCCD AESEV
		AESER AEACN AEREL AEOUT TAETORD EPOCH AESTDTC AEENDTC AESTDY AEENDY
		ASTDT ASTDTF AENDT AENDTF ASTDY AENDY ADURN ADURU TRTEMFL ASEV ASEVN
		RELGR1 RELGR1N AOCCFL AOCCSFL AOCCPFL CQ01NAM;
run;

proc sort out=final.adae data=final.adae;
	by USUBJID descending ASEVN ASTDT AESEQ;
run;

data final.adae;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN AESEQ AETERM AELLT AELLTCD AEDECOD AEPTCD
		AEHLT AEHLTCD AEHLGT AEHLGTCD AEBODSYS AEBDSYCD AESOC AESOCCD AESEV
		AESER AEACN AEREL AEOUT TAETORD EPOCH AESTDTC AEENDTC AESTDY AEENDY
		ASTDT ASTDTF AENDT AENDTF ASTDY AENDY ADURN ADURU TRTEMFL ASEV ASEVN
		RELGR1 RELGR1N AOCCFL AOCCSFL AOCCPFL AOCCIFL CQ01NAM;
	set final.adae;
	label STUDYID="Study Identifier"
		  USUBJID="Unique Subject Identifier" 
		  SITEID="Study Site Identifier" 
		  AGEGR1="Pooled Age Group 1"
		  SEX="Sex" 
		  TRT01P="Planned Treatment for Period 01" 
		  TRT01A="Actual Treatment for Period 01" 
		  TRTSDT="Date of First Exposure to Treatment" 
		  TRTEDT="Date of Last Exposure to Treatment" 
		  ITTFL="Intent-To-Treat Population Flag"
		  SAFFL="Safety Population Flag" 
		  FASFL="Full Analysis Set Population Flag" 
		  PPROTFL="Per-Protocol Population Flag"
		  TRTA="Actual Treatment" 
		  TRTAN="Actual Treatment (N)"
		  AESEQ="Sequence Number"
		  AETERM="Reported Term for the Adverse Event"
		  AELLT="Lowest Level Term"
		  AELLTCD="Lowest Level Term Code"
		  AEDECOD="Dictionary-Derived Term"
		  AEPTCD="Preferred Term Code"
		  AEHLT="High Level Term"
		  AEHLTCD="High Level Term Code"
		  AEHLGT="High Level Group Term"
		  AEHLGTCD="High Level Group Term Code"
		  AEBODSYS="Body System or Organ Class"
		  AEBDSYCD="Body System or Organ Class Code"
		  AESOC="Primary System Organ Class"
		  AESOCCD="Primary System Organ Class Code"
		  AESEV="Severity/Intensity"
		  AESER="Serious Event"
		  AEACN="Action Taken with Study Treatment"
		  AEREL="Causality"
		  AEOUT="Outcome of Adverse Event"
		  TAETORD="Planned Order of Element within Arm"
		  EPOCH="Epoch"
		  AESTDTC="Start Date/Time of Adverse Event"
		  AEENDTC="End Date/Time of Adverse Event"
		  AESTDY="Study Day of Start of Adverse Event"
		  AEENDY="Study Day of End of Adverse Event"
		  ASTDT="Analysis Start Date"
		  ASTDTF="Analysis Start Date Imputation Flag"
		  AENDT="Analysis End Date"
		  AENDTF="Analysis End Date Imputation Flag"
		  ASTDY="Analysis Start Relative Day"
		  AENDY="Analysis End Relative Day"
		  ADURN="Analysis Duration (N)"
		  ADURU="Analysis Duration Units"
		  TRTEMFL="Treatment Emergent Analysis Flag"
		  ASEV="Analysis Severity/Intensity"
		  ASEVN="Analysis Severity/Intensity (N)"
		  RELGR1="Pooled Causality Group 1"
		  RELGR1N="Pooled Causality Group 1 (N)"
		  AOCCFL="1st Occurrence within Subject Flag"
		  AOCCSFL="1st Occurrence of SOC Flag"
		  AOCCPFL="1st Occurrence of Preferred Term Flag"
		  AOCCIFL="1st Max Sev./Int. Occurrence Flag"
		  CQ01NAM="Customized Query 01 Name";
	by USUBJID descending ASEVN ASTDT AESEQ;
	
	if TRTEMFL="Y" and first.USUBJID then
		AOCCIFL="Y";
	else
		AOCCIFL="";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN AESEQ AETERM AELLT AELLTCD AEDECOD AEPTCD
		AEHLT AEHLTCD AEHLGT AEHLGTCD AEBODSYS AEBDSYCD AESOC AESOCCD AESEV
		AESER AEACN AEREL AEOUT TAETORD EPOCH AESTDTC AEENDTC AESTDY AEENDY
		ASTDT ASTDTF AENDT AENDTF ASTDY AENDY ADURN ADURU TRTEMFL ASEV ASEVN
		RELGR1 RELGR1N AOCCFL AOCCSFL AOCCPFL AOCCIFL CQ01NAM;
run;

proc sort out=final.adae data=final.adae;
	by USUBJID AESEQ;
run;