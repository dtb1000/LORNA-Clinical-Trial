/* Creating the ADMH dataset */
proc sql;
	create table admh as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01PN, a.TRT01A, a.TRTSDT, a.TRTEDT,
		   a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   m.MHSEQ, m.MHTERM, m.MHDECOD, m.MHBODSYS, m.MHENRTPT,
		   m.MHENTPT 
	from final.adsl as a
	right join sdtm.mh as m
	on a.USUBJID=m.USUBJID
	order by a.USUBJID, m.MHBODSYS, m.MHDECOD, m.MHSEQ;
quit;

data final.admh;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN MHSEQ MHTERM MHDECOD MHBODSYS MHENRTPT MHENTPT 
		ASTDT AOCCSFL AOCCPFL;
	set admh;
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
		  TRTP="Planned Treatment"
		  TRTPN="Planned Treatment (N)"
		  MHSEQ="Sequence Number"
		  MHTERM="Reported Term for the Medical History"
		  MHDECOD="Dictionary-Derived Term"
		  MHBODSYS="Body System or Organ Class"
		  MHENRTPT="End Relative to Reference Time Point"
		  MHENTPT="End Reference Time Point"
		  ASTDT="Analysis Start Date"
		  AOCCSFL="1st Occurrence of SOC Flag"
		  AOCCPFL="1st Occurrence of Preferred Term Flag";
	format ASTDT date9.;
	by USUBJID MHBODSYS MHDECOD MHSEQ;
	TRTP=TRT01P;
	TRTPN=TRT01PN;
	ASTDT=.;

	if first.MHBODSYS then
		AOCCSFL="Y";
	else
		AOCCSFL="";

	if first.MHDECOD then
		AOCCPFL="Y";
	else
		AOCCPFL="";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL SAFFL 
		FASFL PPROTFL TRTP TRTPN MHSEQ MHTERM MHDECOD MHBODSYS MHENRTPT MHENTPT ASTDT 
		AOCCSFL AOCCPFL;
run;