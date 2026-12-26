* Stats You Can See, Sahil Lab. First analysis in Stata.
* Data: 8,636 runners of the Cherry Blossom ten-mile race, 2005 (race.csv).
* Set the folder with:  cd "C:\your\folder"

clear all
import delimited "race.csv", varnames(1) clear
label variable age "Age in years"
label variable minutes "Running time in minutes"
encode sex, generate(sex_n)

* 1. Look first
summarize age minutes, detail
tabulate sex
histogram minutes, by(sex)

* 2. Compare two groups (Welch)
ttest minutes, by(sex) welch

* 3. Correlation and regression
pwcorr age minutes, sig
regress minutes age
predict fitted, xb
predict misses, residuals
scatter misses age
