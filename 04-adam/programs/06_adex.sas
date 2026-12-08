/* Creating the ADEX dataset */

/* Summarising the EX table */
proc sql;
    create table ex_sum as
    select distinct(USUBJID),
           "NDOSE" as PARAMCD length=7,
           "Number of Doses Received" as PARAM length=27,
           1 as PARAMN,
           count(EXSEQ) as AVAL
    from sdtm.ex
    group by USUBJID
    union all
    select distinct(USUBJID),
           "CUMDOSE" as PARAMCD,
           "Cumulative Dose (mg)" as PARAM,
           2 as PARAMN,
           sum(EXDOSE) as AVAL
    from sdtm.ex
    group by USUBJID
    union all
    select distinct(USUBJID),
           "EXPDUR" as PARAMCD,
           "Duration of Exposure (days)" as PARAM,
           3 as PARAMN,
           . as AVAL
    from sdtm.ex
    group by USUBJID
    union all
    select distinct(USUBJID),
           "COMPL" as PARAMCD,
           "Compliance (%)" as PARAM,
           4 as PARAMN,
           (count(EXSEQ)/4*100) as AVAL
    from sdtm.ex
    group by USUBJID
    order by USUBJID, PARAMN;
quit;

/* Creating the final ADEX dataset */
proc sql;
	create table adex as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01A, a.TRT01AN, a.TRTSDT, a.TRTEDT,
		   a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   e.PARAMCD, e.PARAM, e.PARAMN, e.AVAL
	from final.adsl as a
	left join ex_sum as e
	on a.USUBJID=e.USUBJID
	order by a.USUBJID, e.PARAMN;
quit;

data final.adex;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN PARAMCD PARAM PARAMN AVAL ASTDT AENDT;
	set adex;
	format ASTDT AENDT date9.;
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
		  PARAMCD="Parameter Code"
		  PARAM="Parameter"
		  PARAMN="Parameter (N)"
		  AVAL="Analysis Value"
		  ASTDT="Analysis Start Date"
		  AENDT="Analysis End Date";
	TRTA=TRT01A;
	TRTAN=TRT01AN;
	ASTDT=TRTSDT;
	AENDT=TRTEDT;
	
	if PARAMN=3 then
		AVAL=TRTEDT-TRTSDT+28;
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTA TRTAN PARAMCD PARAM PARAMN AVAL ASTDT AENDT;
run;