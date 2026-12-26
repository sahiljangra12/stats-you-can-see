* Stats You Can See, Sahil Lab. Yes or no outcomes in SPSS.
* Data: the streptomycin trial of 1948, 107 patients (tuberculosis.csv).

GET DATA /TYPE=TXT
  /FILE='tuberculosis.csv'
  /DELCASE=LINE
  /DELIMITERS=","
  /QUALIFIER='"'
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /VARIABLES=
    group A12
    improved F1.0.
EXECUTE.

VALUE LABELS improved 0 'Not improved' 1 'Improved'.
RECODE group ('streptomycin'=1) (ELSE=0) INTO drug.
VALUE LABELS drug 0 'Bed rest' 1 'Streptomycin'.
EXECUTE.

* 1. Shares and the chi-square test.
CROSSTABS /TABLES=drug BY improved /CELLS=COUNT ROW /STATISTICS=CHISQ.

* 2. Logistic regression: Exp(B) is the odds ratio.
LOGISTIC REGRESSION VARIABLES improved WITH drug /PRINT=CI(95).
