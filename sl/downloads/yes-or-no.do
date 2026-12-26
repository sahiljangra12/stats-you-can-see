* Stats You Can See, Sahil Lab. Yes or no outcomes in Stata.
* Data: the streptomycin trial of 1948, 107 patients (tuberculosis.csv).

clear all
import delimited "tuberculosis.csv", varnames(1) clear
generate byte drug = (group == "streptomycin")
label define d 0 "Bed rest" 1 "Streptomycin"
label values drug d

* 1. Shares, chi-square and Fisher's exact test
tabulate drug improved, row chi2 exact

* 2. Logistic regression with odds ratios
logistic improved i.drug
margins drug
