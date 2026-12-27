# Dataset register

Public page: `research/datasets/`. File for programs: `integration/datasets-v1.json`. Both are built by `plus-src/web.py` from the CSV files and from `data/index.html`, so rows, types, gaps, repeated rows and checksums are counted, not typed.

99 files, 2 of them simulated for teaching and marked as such. One was added on 26 December 2026, for the Academy lesson on survival: `data/academy/remission.csv`, made from `MASS/gehan.csv` of Rdatasets. Columns were renamed (time to weeks, cens to ended, treat to treatment, control to placebo); no value was changed. The licences are the ones named by the sources. Where a source only names the licence of an R package, that is what the register says.

Missing: the day on which each file was first downloaded was not recorded in earlier versions. The register gives the day of the last check (2026-12-26) and the SHA-256 instead of inventing a date.

| File | Rows | Columns | Gaps | Repeated rows | Kind | Licence | Source |
|---|---|---|---|---|---|---|---|
| data/episode-1/football_matches.csv | 50093 | 10 | 0 | 0 | observed | CC0 | [International football results from 1872, Mart Jürisoo](https://github.com/martj42/international_results) |
| data/episode-1/countries_2022.csv | 218 | 9 | 77 | 0 | observed | CC BY 4.0 | [Our World in Data: CO₂, energy and COVID datasets (Global Carbon Project, Energy Institute, Ember, Maddison Project)](https://github.com/owid/co2-data) |
| data/episode-1/vietnam_health.csv | 27765 | 9 | 0 | 0 | observed | GPL | [World Bank Living Standards Survey, from the R package Ecdat](https://vincentarelbundock.github.io/Rdatasets/doc/Ecdat/VietNamI.html) |
| data/episode-1/diamonds.csv | 53940 | 10 | 0 | 146 | observed | MIT | [The ggplot2 package](https://ggplot2.tidyverse.org/reference/diamonds.html) |
| data/episode-1/companies.csv | 495 | 6 | 0 | 0 | observed | CC BY-SA 4.0 | [SEC EDGAR company filings and Wikipedia’s list of S&P 500 companies, collected by DataHub](https://github.com/datasets/s-and-p-500-companies-financials) |
| data/python/gapminder.csv | 1704 | 6 | 0 | 0 | observed | CC BY 4.0 | [Gapminder, shared by Plotly](https://www.gapminder.org/data/) |
| data/r/penguins.csv | 344 | 8 | 19 | 0 | observed | CC0 | [Horst, Hill and Gorman; Palmer Station LTER](https://allisonhorst.github.io/palmerpenguins/) |
| data/r/global_temperature.csv | 176 | 2 | 0 | 0 | observed | OGL v3 / CC BY 4.0 | [HadCRUT5, Met Office, collected by DataHub. © British Crown Copyright](https://www.metoffice.gov.uk/hadobs/hadcrut5/) |
| data/episode-2/wages.csv | 3000 | 5 | 0 | 24 | observed | GPL | [Current Population Survey, from the R package ISLR](https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Wage.html) |
| data/episode-2/mammals.csv | 83 | 5 | 34 | 0 | observed | MIT | [Savage and West, 2007, from the R package ggplot2](https://vincentarelbundock.github.io/Rdatasets/doc/ggplot2/msleep.html) |
| data/episode-2/islands.csv | 48 | 2 | 0 | 0 | observed | GPL | [The World Almanac 1975, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/islands.html) |
| data/episode-3/geyser.csv | 272 | 2 | 0 | 16 | observed | GPL | [Härdle, 1991, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/faithful.html) |
| data/episode-3/nottingham.csv | 240 | 3 | 0 | 0 | observed | GPL | [Anderson, 1976, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/nottem.html) |
| data/episode-3/light.csv | 100 | 2 | 0 | 0 | observed | GPL | [A. A. Michelson, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/morley.html) |
| data/episode-4/rivers.csv | 141 | 1 | 0 | 27 | observed | GPL | [The World Almanac 1975, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/rivers.html) |
| data/episode-4/animals.csv | 65 | 3 | 0 | 0 | observed | GPL | [Weisberg, 1985; Rousseeuw and Leroy, 1987, from robustbase](https://vincentarelbundock.github.io/Rdatasets/doc/robustbase/Animals2.html) |
| data/episode-4/ozone.csv | 46 | 3 | 0 | 0 | observed | NASA, free to use | [NASA Ozone Watch](https://ozonewatch.gsfc.nasa.gov/statistics/annual_data.html) |
| data/episode-5/london_births.csv | 82 | 3 | 0 | 0 | observed | GPL | [J. Arbuthnot, 1710, from HistData](https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Arbuthnot.html) |
| data/episode-5/dice.csv | 11 | 2 | 0 | 0 | observed | GPL | [W. F. R. Weldon, 1894, from vcd](https://vincentarelbundock.github.io/Rdatasets/doc/vcd/WeldonDice.html) |
| data/episode-5/titanic.csv | 32 | 5 | 0 | 0 | observed | GPL | [British Board of Trade, 1912, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/Titanic.html) |
| data/episode-5/football_results.csv | 18 | 4 | 0 | 0 | observed | CC0 | [Counted from the football file in this table](https://github.com/martj42/international_results) |
| data/episode-6/emails.csv | 3921 | 5 | 0 | 3885 | observed | GPL-3 | [OpenIntro Statistics](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/email.html) |
| data/episode-6/glucose.csv | 200 | 3 | 0 | 7 | observed | GPL | [US National Institute of Diabetes, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/Pima.tr.html) |
| data/episode-6/hair_eyes.csv | 16 | 3 | 0 | 0 | observed | GPL | [Snee, 1974, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/HairEyeColor.html) |
| data/episode-7/car_policies.csv | 67856 | 3 | 0 | 64473 | observed | GPL | [De Jong and Heller, 2008, from insuranceData](https://vincentarelbundock.github.io/Rdatasets/doc/insuranceData/dataCar.html) |
| data/episode-7/fires.csv | 2167 | 1 | 0 | 557 | observed | GPL | [M. Rytgaard, Copenhagen Re, from evir](https://vincentarelbundock.github.io/Rdatasets/doc/evir/danish.html) |
| data/episode-7/motor.csv | 16 | 4 | 0 | 0 | observed | GPL | [Baxter, Coutts and Ross, 1980, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/Insurance.html) |
| data/episode-8/discoveries.csv | 100 | 2 | 0 | 0 | observed | GPL | [The World Almanac 1975, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/discoveries.html) |
| data/episode-8/families.csv | 13 | 2 | 0 | 0 | observed | GPL | [A. Geissler, 1889, from vcd](https://vincentarelbundock.github.io/Rdatasets/doc/vcd/Saxony.html) |
| data/episode-8/london_squares.csv | 6 | 2 | 0 | 0 | observed | published counts | [R. D. Clarke, Journal of the Institute of Actuaries, 1946](https://en.wikipedia.org/wiki/Poisson_distribution) |
| data/episode-8/football_goals.csv | 61 | 3 | 0 | 0 | observed | CC0 | [Counted from the football file in this table](https://github.com/martj42/international_results) |
| data/episode-9/heights.csv | 1050 | 2 | 0 | 920 | observed | Artistic 2.0 | [Irizarry and Gill, dslabs](https://vincentarelbundock.github.io/Rdatasets/doc/dslabs/heights.html) |
| data/episode-9/births.csv | 1000 | 3 | 19 | 259 | observed | GPL-3 | [US birth records, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/births14.html) |
| data/episode-9/soldiers.csv | 16 | 2 | 0 | 0 | observed | published counts | [A. Quetelet, 1846](https://en.wikipedia.org/wiki/Adolphe_Quetelet) |
| data/episode-10/bird_strikes.csv | 9531 | 5 | 115 | 5685 | observed | GPL-3 | [US Federal Aviation Administration, 1990–1997, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/birds.html) |
| data/episode-10/school_survey.csv | 13583 | 4 | 1610 | 12811 | observed | GPL-3 | [CDC Youth Risk Behavior Surveillance System, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/yrbss.html) |
| data/episode-10/pi_digits.csv | 200 | 2 | 0 | 0 | observed | free to use | [Calculated for this lesson](https://en.wikipedia.org/wiki/Pi) |
| data/episode-10/goals_in_order.csv | 50093 | 1 | 0 | 50067 | observed | CC0 | [Counted from the football file in this table](https://github.com/martj42/international_results) |
| data/episode-11/loans.csv | 10000 | 3 | 0 | 558 | observed | GPL-3 | [Lending Club, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/loans_full_schema.html) |
| data/episode-11/houses.csv | 2930 | 3 | 0 | 13 | observed | GPL-3 | [Ames Assessor’s Office, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/ames.html) |
| data/episode-11/rain.csv | 70 | 2 | 0 | 0 | observed | GPL | [Statistical Abstract of the United States 1975, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/precip.html) |
| data/episode-12/race.csv | 8636 | 3 | 0 | 203 | observed | GPL | [Cherry Blossom Race 2005, from mosaicData](https://vincentarelbundock.github.io/Rdatasets/doc/mosaicData/TenMileRace.html) |
| data/episode-12/credit.csv | 400 | 4 | 0 | 0 | simulated | GPL | [A simulated teaching dataset from the R package ISLR](https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Credit.html) |
| data/episode-12/earth.csv | 29 | 2 | 0 | 0 | observed | GPL | [H. Cavendish, 1798, from HistData](https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Cavendish.html) |
| data/episode-13/sleep.csv | 10 | 3 | 0 | 0 | observed | GPL | [Cushny and Peebles, 1905; Student, 1908, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/sleep.html) |
| data/episode-13/corn.csv | 15 | 3 | 0 | 0 | observed | GPL | [C. Darwin, 1876, from HistData](https://vincentarelbundock.github.io/Rdatasets/doc/HistData/ZeaMays.html) |
| data/episode-13/shoes.csv | 10 | 3 | 0 | 0 | observed | GPL | [Box, Hunter and Hunter, 1978, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/shoes.html) |
| data/episode-14/law_schools.csv | 15 | 3 | 0 | 0 | observed | published values | [B. Efron, Annals of Statistics, 1979](https://doi.org/10.1214/aos/1176344552) |
| data/episode-14/gifted.csv | 36 | 4 | 0 | 0 | observed | GPL-3 | [Graybill and Iyer, 1994, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/gifted.html) |
| data/episode-14/cities.csv | 10 | 3 | 0 | 0 | observed | free to use | [W. G. Cochran, 1977, from the R package boot](https://vincentarelbundock.github.io/Rdatasets/doc/boot/bigcity.html) |
| data/episode-15/promotion.csv | 48 | 2 | 0 | 44 | observed | GPL-3 | [Rosen and Jerdee, 1974, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/gender_discrimination.html) |
| data/episode-15/yawn.csv | 50 | 2 | 0 | 46 | observed | GPL-3 | [MythBusters, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/yawn.html) |
| data/episode-15/tea.csv | 5 | 2 | 0 | 0 | observed | free to use | [Counted for this lesson](https://en.wikipedia.org/wiki/Lady_tasting_tea) |
| data/episode-15/tuberculosis.csv | 107 | 2 | 0 | 103 | observed | MIT | [Medical Research Council, from medicaldata](https://vincentarelbundock.github.io/Rdatasets/doc/medicaldata/strep_tb.html) |
| data/episode-16/dvd.csv | 150 | 2 | 0 | 146 | observed | GPL-3 | [Frederick and others, 2009, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/opportunity_cost.html) |
| data/episode-16/teeth.csv | 60 | 3 | 0 | 5 | observed | GPL | [E. W. Crampton, 1947, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/ToothGrowth.html) |
| data/episode-16/plants.csv | 10 | 4 | 0 | 0 | observed | GPL | [A. J. Dobson, 1983, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/PlantGrowth.html) |
| data/episode-16/classes.csv | 5748 | 3 | 0 | 2860 | observed | GPL | [Project STAR, from Ecdat](https://vincentarelbundock.github.io/Rdatasets/doc/Ecdat/Star.html) |
| data/episode-17/polio.csv | 8 | 4 | 0 | 0 | observed | GPL | [T. Francis Jr., 1955, from HistData](https://vincentarelbundock.github.io/Rdatasets/doc/HistData/PolioTrials.html) |
| data/episode-17/malaria.csv | 20 | 2 | 0 | 17 | observed | GPL-3 | [Lyke and others, 2017, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/malaria.html) |
| data/episode-17/heart.csv | 2 | 3 | 0 | 0 | observed | GPL-3 | [Graham and others, 2010, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/avandia.html) |
| data/episode-18/aircon.csv | 12 | 2 | 0 | 0 | observed | free to use | [F. Proschan, 1963, from the R package boot](https://vincentarelbundock.github.io/Rdatasets/doc/boot/aircondit.html) |
| data/episode-18/quakes.csv | 1000 | 3 | 0 | 5 | observed | GPL | [Harvard PRIM-H project, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/quakes.html) |
| data/episode-18/coal.csv | 7 | 2 | 0 | 0 | observed | free to use | [R. G. Jarrett, 1979, from the R package boot](https://vincentarelbundock.github.io/Rdatasets/doc/boot/coal.html) |
| data/episode-19/shots.csv | 133 | 3 | 0 | 0 | observed | GPL-3 | [OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/kobe_basket.html) |
| data/episode-19/cpr.csv | 90 | 2 | 0 | 86 | observed | GPL-3 | [Böttiger and others, 2001, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/cpr.html) |
| data/episode-19/ipod.csv | 3 | 3 | 0 | 0 | observed | GPL-3 | [Minson, Ruedy and Schweitzer, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/ask.html) |
| data/episode-20/cholera.csv | 38 | 4 | 0 | 0 | observed | GPL | [W. Farr, 1852, from HistData](https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Cholera.html) |
| data/episode-20/infants.csv | 101 | 4 | 0 | 0 | observed | GPL | [Leinhardt and Wasserman, 1979, from carData](https://vincentarelbundock.github.io/Rdatasets/doc/carData/Leinhardt.html) |
| data/episode-20/anscombe.csv | 11 | 8 | 0 | 0 | observed | GPL | [F. J. Anscombe, 1973, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/anscombe.html) |
| data/episode-21/aid.csv | 50 | 2 | 0 | 0 | observed | GPL-3 | [OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/elmhurst.html) |
| data/episode-21/heights.csv | 928 | 2 | 0 | 826 | observed | GPL | [F. Galton, 1886, from HistData](https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Galton.html) |
| data/episode-21/braking.csv | 50 | 2 | 0 | 1 | observed | GPL | [M. Ezekiel, 1930, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/cars.html) |
| data/episode-22/schools.csv | 420 | 5 | 0 | 0 | observed | GPL | [Stock and Watson, from AER](https://vincentarelbundock.github.io/Rdatasets/doc/AER/CASchools.html) |
| data/episode-22/game.csv | 143 | 5 | 0 | 12 | observed | GPL-3 | [OpenIntro, 2009](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/mariokart.html) |
| data/episode-22/berkeley.csv | 12 | 4 | 0 | 0 | observed | GPL | [Bickel and others, 1975, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/UCBAdmissions.html) |
| data/episode-23/races.csv | 35 | 4 | 0 | 0 | observed | GPL | [A. C. Atkinson, 1986, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/hills.html) |
| data/episode-23/trees.csv | 31 | 3 | 0 | 0 | observed | GPL | [Ryan and others, 1976, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/trees.html) |
| data/episode-23/weights.csv | 15 | 2 | 0 | 0 | observed | GPL | [World Almanac, 1975, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/women.html) |
| data/episode-24/helmet.csv | 133 | 2 | 0 | 1 | observed | GPL | [Silverman, 1985, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/mcycle.html) |
| data/episode-24/cars.csv | 392 | 4 | 0 | 0 | observed | GPL-2 | [StatLib, Carnegie Mellon, from ISLR](https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Auto.html) |
| data/episode-24/beer.csv | 16 | 3 | 0 | 0 | observed | GPL-3 | [Malkevitch and Lesser, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/bac.html) |
| data/episode-25/diabetes.csv | 442 | 11 | 0 | 0 | observed | BSD-3 | [Efron and others, 2004, from scikit-learn](https://scikit-learn.org/stable/datasets/toy_dataset.html) |
| data/episode-25/baseball.csv | 263 | 17 | 0 | 0 | observed | GPL-2 | [StatLib, from ISLR](https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Hitters.html) |
| data/episode-25/cement.csv | 13 | 5 | 0 | 0 | observed | GPL | [Woods and others, 1932, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/cement.html) |
| data/episode-26/cv.csv | 4870 | 6 | 0 | 4530 | observed | GPL-3 | [Bertrand and Mullainathan, 2004, OpenIntro](https://vincentarelbundock.github.io/Rdatasets/doc/openintro/resume.html) |
| data/episode-26/cards.csv | 10000 | 4 | 0 | 3 | simulated | GPL-2 | [James and others, from ISLR](https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Default.html) |
| data/episode-26/orings.csv | 23 | 2 | 0 | 5 | observed | GPL-2 | [Dalal and others, 1989, from vcd](https://vincentarelbundock.github.io/Rdatasets/doc/vcd/SpaceShuttle.html) |
| data/episode-27/insurance.csv | 5822 | 7 | 0 | 3476 | observed | GPL-2 | [Sentient Machine Research, 2000, from ISLR](https://vincentarelbundock.github.io/Rdatasets/doc/ISLR/Caravan.html) |
| data/episode-27/spam.csv | 4601 | 7 | 0 | 1563 | observed | GPL | [Hopkins and others, 1999, from DAAG](https://vincentarelbundock.github.io/Rdatasets/doc/DAAG/spam7.html) |
| data/episode-27/cells.csv | 10 | 3 | 0 | 0 | observed | GPL | [W. H. Wolberg, University of Wisconsin, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/biopsy.html) |
| data/episode-28/fish.csv | 147 | 4 | 0 | 0 | observed | GPL-2 | [Bailey and others, 2009, from COUNT](https://vincentarelbundock.github.io/Rdatasets/doc/COUNT/fishing.html) |
| data/episode-28/articles.csv | 915 | 5 | 0 | 396 | observed | GPL-2 | [J. S. Long, 1990, from pscl](https://vincentarelbundock.github.io/Rdatasets/doc/pscl/bioChemists.html) |
| data/episode-28/ships.csv | 34 | 5 | 0 | 0 | observed | GPL | [McCullagh and Nelder, 1983, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/ships.html) |
| data/episode-28/horses.csv | 280 | 3 | 0 | 0 | observed | GPL-2 | [L. von Bortkiewicz, 1898, from pscl](https://vincentarelbundock.github.io/Rdatasets/doc/pscl/prussian.html) |
| data/episode-29/digits.csv | 1797 | 65 | 0 | 0 | observed | CC BY 4.0 | [Alpaydin and Kaynak, 1998, UCI, from scikit-learn](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) |
| data/episode-29/iris.csv | 150 | 5 | 0 | 1 | observed | GPL | [E. Anderson, 1935, from R](https://vincentarelbundock.github.io/Rdatasets/doc/datasets/iris.html) |
| data/episode-29/leaves.csv | 61 | 3 | 0 | 0 | observed | GPL | [King and Maindonald, 1999, from DAAG](https://vincentarelbundock.github.io/Rdatasets/doc/DAAG/leafshape17.html) |
| data/academy/remission.csv | 42 | 4 | 0 | 0 | observed | GPL-2 or GPL-3 | [Freireich et al., 1963, and Gehan, 1965, from MASS](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/gehan.html) |
