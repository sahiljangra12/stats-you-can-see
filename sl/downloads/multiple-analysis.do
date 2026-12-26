* Datawise, Sahil Lab. Multiple analysis in Stata.
* Data 1: 143 online auctions of a racing game (auctions.csv).
* Data 2: 263 baseball players, 1986 season (baseball.csv).

clear all
import delimited "auctions.csv", varnames(1) clear
* Two auctions sold a whole box of games. They answer another question.
drop if price >= 100
generate byte new = (condition == "new")
generate byte photo_yes = (photo == "yes")
recode wheels (0=0) (1=1) (2/max=2), generate(wheel_group)

* 1. Many groups: ANOVA with Tukey
oneway price wheel_group, tabulate
pwmean price, over(wheel_group) mcompare(tukey) effects

* 2. Every pair at once
pwcorr price new wheels days photo_yes, sig
graph matrix price wheels days

* 3. Multiple regression, first alone, then together
regress price new
regress price new wheels days photo_yes
estat vif
rvfplot, yline(0)
regress price new wheels days photo_yes, vce(robust)

* 4. An interaction
regress price i.new##c.wheels
margins new, at(wheels=(0(1)4))
marginsplot

* 5. Many columns: principal components
import delimited "baseball.csv", varnames(1) case(preserve) clear
pca AtBat Hits HmRun Runs RBI Walks Years CAtBat CHits CHmRun CRuns CRBI CWalks, mineigen(1)
rotate, varimax
screeplot
