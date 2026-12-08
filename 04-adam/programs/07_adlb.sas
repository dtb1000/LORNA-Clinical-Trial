/* Creating the ADLB dataset */

/* Making the LB parameter table */
proc sql;
    create table lb_param (
    PARAMCD varchar(3),
    PARAM varchar(32),
    PARAMN num(1),
    PARCAT1 varchar(10)
    );
    insert into lb_param
    values("ALT", "Alanine Aminotransferase (U/L)", 1, "CHEMISTRY")
    values("AST", "Aspartate Aminotransferase (U/L)", 2, "CHEMISTRY")
    values("CRP", "C Reactive Protein (mg/L)", 3, "CHEMISTRY")
    values("HGB", "Hemoglobin (g/dL)", 4, "HEMATOLOGY");
quit;

/* Creating the initial ADLB dataset */
proc sql;
	create table adlb as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01PN, a.TRT01A, a.TRT01AN, a.TRTSDT,
		   a.TRTEDT, a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   lb.LBSEQ, lb.LBTESTCD, lb.LBSTRESN, lb.LBDTC,
		   lb.LBSTNRLO, lb.LBSTNRHI, lb.LBNRIND,
		   l.PARAMCD, l.PARAM, l.PARAMN, l.PARCAT1
	from final.adsl as a
	left join sdtm.lb as lb
	on a.USUBJID=lb.USUBJID
	left join lb_param as l
	on lb.LBTESTCD=l.PARAMCD
	order by a.USUBJID, lb.LBSEQ;
quit;

data adlb;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ANRLO ANRHI ANRIND;
	set adlb;
	length AVISIT $9;
	format ADT date9.;
	TRTP=TRT01P;
	TRTPN=TRT01PN;
	TRTA=TRT01A;
	TRTAN=TRT01AN;
	AVAL=LBSTRESN;
	ADT=input(LBDTC, yymmdd10.);
	ANRLO=LBSTNRLO;
	ANRHI=LBSTNRHI;
	ANRIND=LBNRIND;
	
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
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ANRLO ANRHI ANRIND;
run;

/* Assigning ABLFL="Y" to the last non-missing AVAL before/on TRTSDT */
proc sort data=adlb;
	by USUBJID PARAMCD ADT LBSEQ;
run;

data baseline;
	set adlb;
	by USUBJID PARAMCD ADT LBSEQ;
	where not missing(AVAL) and ADT<=TRTSDT;
	if last.PARAMCD;
	ABLFL = "Y";
	keep USUBJID PARAMCD ADT LBSEQ ABLFL;
run;

proc sort out=baseline data=baseline;
	by USUBJID PARAMCD ADT LBSEQ;
run;

/* Merging the baseline table with the main ADLB table*/
data adlb;
	merge adlb baseline;
	by USUBJID PARAMCD ADT LBSEQ;
run;

proc sort out=adlb data=adlb;
	by USUBJID LBSEQ PARAMCD AVISITN;
run;

/* Creating a table of baseline labs and merging it with the main ADLB table */
proc sql;
	create table baseline_labs as
	select USUBJID, PARAMN, PARAMCD, AVAL as BASE, ANRIND as BNRIND
	from adlb
	where ABLFL="Y"
	order by PARAMCD, USUBJID;
	create table final.adlb as
	select l.*,
		   b.BASE, b.BNRIND
	from adlb as l
	left join baseline_labs as b
	on l.USUBJID=b.USUBJID and l.PARAMCD=b.PARAMCD
	order by l.USUBJID, l.LBSEQ, l.PARAMCD, l.AVISITN;
quit;

/* Deriving CHG, PCHG, and ANL01FL */
data adlb;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANRLO ANRHI ANRIND
		BNRIND TARGET ;
	set final.adlb;
	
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
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANRLO ANRHI ANRIND
		BNRIND TARGET;
run;

proc sort out=adlb data=adlb;
	by USUBJID PARAMCD AVISITN descending ADY;
run;

data adlb;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANRLO ANRHI ANRIND
		BNRIND ANL01FL;
	set adlb;
	by USUBJID PARAMCD AVISITN;
	
	if (first.AVISITN and AVAL ne . and TARGET ne .) or ABLFL="Y" then
		ANL01FL="Y";
	else
		ANL01FL="";		
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANRLO ANRHI ANRIND
		BNRIND ANL01FL;
run;

/* Creating tables for CRIT1, CRIT2, and CRIT3 */
proc sql;
	create table crit1 as
	select USUBJID, PARAMCD, ADY, AVISITN,
		   case
		   		when AVAL>3*ANRHI then "Y"
		   		else "N"
		   end as CRIT1FL
	from adlb
	where (PARAMCD in("ALT", "AST")) and
		  ADY>1 and
		  AVAL ne .;
	create table crit2 as
	select USUBJID, PARAMCD, ADY, AVISITN,
		   case
		   		when CHG<=-2 then "Y"
		   		else "N"
		   end as CRIT2FL
	from adlb
	where PARAMCD="HGB" and
		  ADY>1 and
		  CHG ne .;
	create table crit3_crp as
	select USUBJID, PARAMCD, ADY, AVISITN,
		   case
		   		when PCHG<=-50 then "Y"
		   		else "N"
		   end as CRIT3FL
	from adlb
	where PARAMCD="CRP" and
		  PCHG ne . and
		  ANL01FL="Y" and
		  AVISITN=12;
	create table crit3_alt_ast as
	select USUBJID, PARAMCD, ADY, AVISITN,
		   case
		   		when AVAL<=ANRHI then "Y"
		   		else "N"
		   end as CRIT3FL
	from adlb
	where (PARAMCD in("ALT", "AST")) and
		  BASE ne . and
		  BASE>ANRHI and
		  ANL01FL="Y" and
		  AVISITN=12;
	create table crit3_hgb as
	select USUBJID, PARAMCD, ADY, AVISITN,
		   case
		   		when CHG>1 then "Y"
		   		else "N"
		   end as CRIT3FL
	from adlb
	where PARAMCD="HGB" and
		  BASE ne . and
		  BASE<ANRLO and
		  ANL01FL="Y" and
		  AVISITN=12;
quit;

/* Merging all CRIT3FL tables into one table */
proc sql;
	create table crit3 as
	select *
	from crit3_alt_ast
	union all
	select *
	from crit3_crp
	union all
	select *
	from crit3_hgb
	order by USUBJID;
quit;

/* Merging all CRIT tables into the main ADLB table*/
proc sql;
	create table final.adlb as
	select a.*,
		   c1.CRIT1FL,
		   c2.CRIT2FL,
		   c3.CRIT3FL
	from adlb as a
	left join crit1 as c1
	on a.USUBJID=c1.USUBJID and a.PARAMCD=c1.PARAMCD and a.ADY=c1.ADY
	left join crit2 as c2
	on a.USUBJID=c2.USUBJID and a.PARAMCD=c2.PARAMCD and a.ADY=c2.ADY
	left join crit3 as c3
	on a.USUBJID=c3.USUBJID and a.PARAMCD=c3.PARAMCD and a.ADY=c3.ADY;
quit;

/* Making the final ADLB table */
data final.adlb;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANRLO ANRHI ANRIND
		BNRIND ANL01FL CRIT1 CRIT1FL CRIT2 CRIT2FL CRIT3 CRIT3FL;
	set final.adlb;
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
		  PARCAT1="Parameter Category 1"
		  LBSEQ="Sequence Number"
		  AVAL="Analysis Value"
		  ADT="Analysis Date"
		  ADY="Analysis Relative Day"
		  AVISIT="Analysis Visit"
		  AVISITN="Analysis Visit (N)"
		  ABLFL="Baseline Record Flag"
		  BASE="Baseline Value"
		  CHG="Change from Baseline"
		  PCHG="Percent Change from Baseline"
		  ANRLO="Analysis Normal Range Lower Limit"
		  ANRHI="Analysis Normal Range Upper Limit"
		  ANRIND="Analysis Reference Range Indicator"
		  BNRIND="Baseline Reference Range Indicator"
		  ANL01FL="Analysis Flag 01"
		  CRIT1="Analysis Criterion 1"
		  CRIT1FL="Criterion 1 Evaluation Result Flag"
		  CRIT2="Analysis Criterion 2"
		  CRIT2FL="Criterion 2 Evaluation Result Flag"
		  CRIT3="Analysis Criterion 3"
		  CRIT3FL="Criterion 3 Evaluation Result Flag";
	length CRIT1 $13 CRIT2 $34 CRIT3 $62;
	
	if not missing(CRIT1FL) and PARAMCD="ALT" then
		CRIT1="ALT > 3 x ULN";
	else if not missing(CRIT1FL) and PARAMCD="AST" then
		CRIT1="AST > 3 x ULN";
	else
		CRIT1="";
	if not missing(CRIT2FL) and PARAMCD="HGB" then
		CRIT2="Decrease from baseline >= 2.0 g/dL";
	else
		CRIT2="";
	if not missing(CRIT3FL) and PARAMCD="CRP" then
		CRIT3="Week 12 reduction from baseline of at least 50%";
	else if not missing(CRIT3FL) and PARAMCD="ALT" then
		CRIT3="Week 12 value <= ULN when baseline > ULN";
	else if not missing(CRIT3FL) and PARAMCD="AST" then
		CRIT3="Week 12 value <= ULN when baseline > ULN";
	else if not missing(CRIT3FL) and PARAMCD="HGB" then
		CRIT3="Week 12 increase from baseline >= 1.0 g/dL when baseline < LLN";
	else
		CRIT3="";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN TRTA TRTAN PARAMCD PARAM PARAMN PARCAT1
		LBSEQ AVAL ADT ADY AVISIT AVISITN ABLFL BASE CHG PCHG ANRLO ANRHI ANRIND
		BNRIND ANL01FL CRIT1 CRIT1FL CRIT2 CRIT2FL CRIT3 CRIT3FL;
run;

proc sort out=final.adlb data=final.adlb;
	by USUBJID LBSEQ AVISITN PARAMCD ADT;
run;