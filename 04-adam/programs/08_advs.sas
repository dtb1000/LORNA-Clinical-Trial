/* Creating the ADVS dataset */

/* Summarising the VS table */
proc sql;
    create table vs_param (
    PARAMCD varchar(6),
    PARAM varchar(31),
    PARAMN num(1)
    );
    insert into vs_param
    values("SYSBP", "Systolic Blood Pressure (mmHg)", 1)
    values("DIABP", "Diastolic Blood Pressure (mmHg)", 2)
    values("HR", "Heart Rate (beats/min)", 3)
    values("RESP", "Respiratory Rate (breaths/min)", 4)
    values("TEMP", "Temperature (C)", 5)
    values("WEIGHT", "Weight (kg)", 6);
quit;

/* Creating the initial ADVS dataset */
proc sql;
	create table advs as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01PN, a.TRT01A, a.TRT01AN, a.TRTSDT,
		   a.TRTEDT, a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   vs.VSSEQ, vs.VSTESTCD, vs.VSSTRESN, vs.VSDTC,
		   v.PARAMCD, v.PARAM, v.PARAMN
	from final.adsl as a
	left join sdtm.vs as vs
	on a.USUBJID=vs.USUBJID
	left join vs_param as v
	on vs.VSTESTCD=v.PARAMCD
	order by a.USUBJID, vs.VSSEQ;
quit;

data advs;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN VSSEQ
		AVAL ADT ADY AVISIT AVISITN;
	set advs;
	length AVISIT $9;
	format ADT date9.;
	TRTP=TRT01P;
	TRTPN=TRT01PN;
	TRTA=TRT01A;
	TRTAN=TRT01AN;
	AVAL=VSSTRESN;
	ADT=input(VSDTC, yymmdd10.);
	
	if ADT>=TRTSDT then
		ADY=ADT-TRTSDT+1;
	else if ADT<TRTSDT then
		ADY=ADT-TRTSDT;
	if missing(ADY) then
		do;
			AVISIT="";
			AVISITN=.;
		end;
	else if ADY<1 then
		do;
			AVISIT="Screening";
			AVISITN=-1;
		end;
	else if ADY=1 then
		do;
			AVISIT="Baseline";
			AVISITN=0;
		end;
	else if 2<=ADY<=43 then
		do;
			AVISIT="Week 4";
			AVISITN=4;
		end;
	else if 44<=ADY<=71 then
		do;
			AVISIT="Week 8";
			AVISITN=8;
		end;
	else if 72<=ADY<=99 then
		do;
			AVISIT="Week 12";
			AVISITN=12;
		end;
	else if 100<=ADY<=141 then
		do;
			AVISIT="Week 16";
			AVISITN=16;
		end;
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN VSSEQ
		AVAL ADT ADY AVISIT AVISITN;
run;

/* Assigning ABLFL="Y" to the last non-missing AVAL before/on TRTSDT */
proc sort data=advs;
	by USUBJID PARAMCD ADT VSSEQ;
run;

data baseline;
	set advs;
	by USUBJID PARAMCD ADT VSSEQ;
	where not missing(AVAL) and ADT<=TRTSDT;
	if last.PARAMCD;
	ABLFL = "Y";
	keep USUBJID PARAMCD ADT VSSEQ ABLFL;
run;

proc sort out=baseline data=baseline;
	by USUBJID PARAMCD ADT VSSEQ;
run;

/* Merging the baseline table with the main ADVS table*/
data advs;
	merge advs baseline;
	by USUBJID PARAMCD ADT VSSEQ;
run;

proc sort out=advs data=advs;
	by USUBJID VSSEQ PARAMCD AVISITN;
run;

/* Creating a table of baseline labs and merging it with the main ADVS table */
proc sql;
	create table baseline_labs as
	select USUBJID, PARAMN, PARAMCD, AVAL as BASE
	from advs
	where ABLFL="Y"
	order by PARAMCD, USUBJID;
	create table final.advs as
	select v.*,
		   b.BASE
	from advs as v
	left join baseline_labs as b
	on v.USUBJID=b.USUBJID and v.PARAMCD=b.PARAMCD
	order by v.USUBJID, v.VSSEQ, v.PARAMCD, v.AVISITN;
quit;

/* Deriving CHG, PCHG, and ANL01FL */
data advs;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN VSSEQ
		AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG TARGET;
	set final.advs;
	
	if ADY>1 and not missing(AVAL) and not missing(BASE) then
		CHG=round(AVAL-BASE, 0.1);
	else
		CHG=.;
	if not missing(CHG) and BASE not in (., 0) then
		PCHG=round((CHG/BASE)*100, 0.01);
	else
		PCHG=.;
	
	if AVISITN in (-1, 0) then
		TARGET=.;
	else if AVISITN in (4, 8, 12, 16) then
		TARGET=(AVISITN*7)+1;
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN VSSEQ
		AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG TARGET;
run;

proc sort out=advs data=advs;
	by USUBJID PARAMCD AVISITN descending ADY;
run;

data final.advs;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN VSSEQ
		AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANL01FL;
	set advs;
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
		  TRTA="Actual Treatment" 
		  TRTAN="Actual Treatment (N)"
		  PARAMCD="Parameter Code"
		  PARAM="Parameter"
		  PARAMN="Parameter (N)"
		  VSSEQ="Sequence Number"
		  AVAL="Analysis Value"
		  ADT="Analysis Date"
		  ADY="Analysis Relative Day"
		  AVISIT="Analysis Visit"
		  AVISITN="Analysis Visit (N)"
		  ABLFL="Baseline Record Flag"
		  BASE="Baseline Value"
		  CHG="Change from Baseline"
		  PCHG="Percent Change from Baseline"
		  ANL01FL="Analysis Flag 01";
	by USUBJID PARAMCD AVISITN;
	
	if (first.AVISITN and AVAL ne . and TARGET ne .) or ABLFL="Y" then
		ANL01FL="Y";
	else
		ANL01FL="";		
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN VSSEQ
		AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANL01FL;
run;