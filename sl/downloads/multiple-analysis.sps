* Datawise, Sahil Lab. Multiple analysis in SPSS.
* Data 1: 143 online auctions of a racing game (auctions.csv).
* Data 2: 263 baseball players, 1986 season (baseball.csv).

GET DATA /TYPE=TXT
  /FILE='auctions.csv'
  /DELCASE=LINE
  /DELIMITERS=","
  /QUALIFIER='"'
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /VARIABLES=
    price F8.2
    condition A8
    wheels F2.0
    days F2.0
    photo A3.
EXECUTE.

* Two auctions sold a whole box of games. They answer another question.
SELECT IF (price < 100).
RECODE condition ('new'=1) (ELSE=0) INTO new.
RECODE photo ('yes'=1) (ELSE=0) INTO photo_yes.
VARIABLE LABELS new 'Game is new' /wheels 'Steering wheels in the box' /days 'Length of the auction' /photo_yes 'Real photo'.
EXECUTE.

* 1. Many groups: ANOVA with Tukey.
RECODE wheels (0=0) (1=1) (2 THRU HIGHEST=2) INTO wheel_group.
EXECUTE.
ONEWAY /VARIABLES=price BY wheel_group /STATISTICS=DESCRIPTIVES /POSTHOC=TUKEY.

* 2. Every pair at once.
CORRELATIONS /VARIABLES=price new wheels days photo_yes.

* 3. Multiple regression, first alone, then together.
REGRESSION /STATISTICS=COEFF R ANOVA CI(95) /DEPENDENT=price /METHOD=ENTER new.
REGRESSION /STATISTICS=COEFF R ANOVA CI(95) TOL /DEPENDENT=price /METHOD=ENTER new wheels days photo_yes.

* 4. An interaction is a product.
COMPUTE new_wheels = new * wheels.
EXECUTE.
REGRESSION /STATISTICS=COEFF R ANOVA CI(95) /DEPENDENT=price /METHOD=ENTER new wheels new_wheels.

* 5. Many columns: principal components.
GET DATA /TYPE=TXT
  /FILE='baseball.csv'
  /DELCASE=LINE
  /DELIMITERS=","
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /VARIABLES=
    AtBat F4.0 Hits F4.0 HmRun F4.0 Runs F4.0 RBI F4.0 Walks F4.0 Years F4.0
    CAtBat F6.0 CHits F6.0 CHmRun F6.0 CRuns F6.0 CRBI F6.0 CWalks F6.0
    PutOuts F6.0 Assists F6.0 Errors F4.0 Salary F8.3.
EXECUTE.
FACTOR /VARIABLES=AtBat Hits HmRun Runs RBI Walks Years CAtBat CHits CHmRun CRuns CRBI CWalks
  /PRINT=INITIAL EXTRACTION ROTATION
  /CRITERIA=MINEIGEN(1)
  /EXTRACTION=PC
  /ROTATION=VARIMAX.
