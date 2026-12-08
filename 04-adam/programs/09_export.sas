/* Adding dataset labels to the final ADaM datasets and exporting them as XPT (version 5) and CSV files */

/* Output folders, taken from the CSV and XPT librefs in the libname program (run that first) */
%let csvpath=%sysfunc(pathname(csv));
%let xptpath=%sysfunc(pathname(xpt));

/* The ADaM datasets */
%let adam=ADAE ADCM ADDV ADEX ADLB ADMH ADSL ADVS;

/* 1. Adding the dataset labels */
proc datasets lib=final nolist;
	modify adae (label="Adverse Events Analysis Dataset");
	modify adcm (label="Concomitant Medications Analysis Dataset");
	modify addv (label="Protocol Deviations Analysis Dataset");
	modify adex (label="Exposure Analysis Dataset");
	modify adlb (label="Laboratory Analysis Dataset");
	modify admh (label="Medical History Analysis Dataset");
	modify adsl (label="Subject-Level Analysis Dataset");
	modify advs (label="Vital Signs Analysis Dataset");
quit;

/* 2. Exporting each dataset as a version 5 XPT file */
%macro export_xpt;
	%local i ds;

	%do i=1 %to %sysfunc(countw(&adam));
		%let ds=%scan(&adam, &i);
		filename outfile "&xptpath./%sysfunc(lowcase(&ds)).xpt";
		%loc2xpt(libref=final, memlist=&ds, filespec=outfile, format=V5);
		filename outfile clear;
	%end;
%mend export_xpt;

%export_xpt;

/* 3. Exporting each dataset as a CSV file */
%macro export_csv;
	%local i ds;

	%do i=1 %to %sysfunc(countw(&adam));
		%let ds=%scan(&adam, &i);

		proc export data=final.&ds
			outfile="&csvpath./%sysfunc(lowcase(&ds)).csv"
			dbms=csv
			replace;
		run;
	%end;
%mend export_csv;

%export_csv;