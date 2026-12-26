* Stats You Can See, Sahil Lab. First analysis in SPSS.
* Data: 8,636 runners of the Cherry Blossom ten-mile race, 2005 (race.csv).
* Put this file and race.csv in one folder and change the path below if needed.

GET DATA /TYPE=TXT
  /FILE='race.csv'
  /DELCASE=LINE
  /DELIMITERS=","
  /QUALIFIER='"'
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /VARIABLES=
    age F3.0
    sex A1
    minutes F6.2.
EXECUTE.

VARIABLE LABELS age 'Age in years' /sex 'Sex' /minutes 'Running time in minutes'.
VALUE LABELS sex 'F' 'Women' 'M' 'Men'.

* 1. Look first.
DESCRIPTIVES VARIABLES=age minutes /STATISTICS=MEAN STDDEV MIN MAX.
FREQUENCIES VARIABLES=sex.
EXAMINE VARIABLES=minutes BY sex /PLOT=NONE /STATISTICS=DESCRIPTIVES.

* 2. Compare two groups: Welch is the line "equal variances not assumed".
T-TEST GROUPS=sex('F' 'M') /VARIABLES=minutes.

* 3. Correlation and regression.
CORRELATIONS /VARIABLES=age minutes /PRINT=TWOTAIL.
REGRESSION /STATISTICS=COEFF R ANOVA CI(95) /DEPENDENT=minutes /METHOD=ENTER age.
