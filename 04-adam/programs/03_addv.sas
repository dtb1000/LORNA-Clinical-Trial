/* Creating the ADDV dataset */
proc sql;
	create table addv as
	select a.STUDYID, a.USUBJID, a.SITEID, a.AGEGR1, a.SEX, 
		   a.TRT01P, a.TRT01PN, a.TRT01A, a.TRTSDT, a.TRTEDT,
		   a.ITTFL, a.SAFFL, a.FASFL, a.PPROTFL,
		   d.DVSEQ, d.DVTERM, d.DVCAT, d.DVSCAT, d.EPOCH,
		   d.DVSTDTC, d.DVSTDY 
	from final.adsl as a
	right join sdtm.dv as d
	on a.USUBJID=d.USUBJID
	order by a.USUBJID, d.DVSEQ;
quit;

data final.addv;
	retain STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL 
		SAFFL FASFL PPROTFL TRTP TRTPN DVSEQ DVTERM DVCAT DVSCAT EPOCH DVSTDTC DVSTDY 
		ASTDT ASTDY AOCCFL _temp;
	set addv;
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
		  DVSEQ="Sequence Number" 
		  DVTERM="Protocol Deviation Term"
		  DVCAT="Category for Protocol Deviation" 
		  DVSCAT="Subcategory for Protocol Deviation"
		  EPOCH="Epoch" 
		  DVSTDTC="Start Date/Time of Deviation" 
		  DVSTDY="Study Day of Start of Deviation"
		  ASTDT="Analysis Start Date" 
		  ASTDY="Analysis Start Relative Day" 
		  AOCCFL="1st Occurrence within Subject Flag";
	format ASTDT date9.;
	by USUBJID DVSEQ;
	TRTP=TRT01P;
	TRTPN=TRT01PN;
	ASTDT=input(DVSTDTC, yymmdd10.);
	ASTDY=ASTDT-TRTSDT+1;

	if first.USUBJID then
		_temp=0;

	if DVSCAT="IMPORTANT" and _temp=0 then
		do;
			AOCCFL="Y";
			_temp=1;
		end;
	else
		AOCCFL="";
	keep STUDYID USUBJID SITEID AGEGR1 SEX TRT01P TRT01A TRTSDT TRTEDT ITTFL SAFFL 
		FASFL PPROTFL TRTP TRTPN DVSEQ DVTERM DVCAT DVSCAT EPOCH DVSTDTC DVSTDY ASTDT 
		ASTDY AOCCFL;
run;