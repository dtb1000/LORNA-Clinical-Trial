/* Creating the ADCM dataset */
proc sql;
	create table adcm as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01A, a.TRT01AN, a.TRTSDT, a.TRTEDT,
		   a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   c.CMSEQ, c.CMTRT, c.CMINDC, c.CMCLAS, c.CMCLASCD,
		   c.CMDOSE, c.CMDOSU, c.CMDOSFRM, c.CMDOSFRQ, c.CMROUTE,
		   c.CMENRTPT, c.CMENTPT
	from final.adsl as a
	right join sdtm.cm as c
	on a.USUBJID=c.USUBJID
	order by a.USUBJID, c.CMSEQ;
quit;

data final.adcm;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN CMSEQ CMTRT CMINDC CMCLAS CMCLASCD CMDOSE
		CMDOSU CMDOSFRM CMDOSFRQ CMROUTE CMENRTPT CMENTPT ASTDT AENDT PREFL
		ONTRTFL;
	set adcm;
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
		  CMSEQ="Sequence Number"
		  CMTRT="Reported Name of Drug, Med, or Therapy"
		  CMINDC="Indication"
		  CMCLAS="Medication Class"
		  CMCLASCD="Medication Class Code"
		  CMDOSE="Dose per Administration"
		  CMDOSU="Dose Units"
		  CMDOSFRM="Dose Form"
		  CMDOSFRQ="Dosing Frequency per Interval"
		  CMROUTE="Route of Administration"
		  CMENRTPT="End Relative to Reference Time Point"
		  CMENTPT="End Reference Time Point"
		  ASTDT="Analysis Start Date"
		  AENDT="Analysis End Date"
		  PREFL="Pre-treatment Flag"
		  ONTRTFL="On Treatment Record Flag";
	format ASTDT AENDT date9.;
	by USUBJID CMSEQ;
	TRTA=TRT01A;
	TRTAN=TRT01AN;
	ASTDT=.;
	AENDT=.;
	PREFL="Y";
	ONTRTFL="Y";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN CMSEQ CMTRT CMINDC CMCLAS CMCLASCD CMDOSE
		CMDOSU CMDOSFRM CMDOSFRQ CMROUTE CMENRTPT CMENTPT ASTDT AENDT PREFL
		ONTRTFL;
run;