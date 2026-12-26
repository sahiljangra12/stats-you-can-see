"""The 49 books of the brief. Typed by hand, then compared with Open Library and Crossref by automation/verify_books.py, which writes data/books_checked.json.
no | field | title | authors | edition | year | publisher | official page | free legal copy | what is free | level"""
_B="""
1|Mathematics|Mathematics for Machine Learning|Marc Peter Deisenroth; A. Aldo Faisal; Cheng Soon Ong|1st|2020|Cambridge University Press|https://mml-book.github.io/|https://mml-book.github.io/|PDF for personal use, by permission of the publisher|2
2|Mathematics|Introduction to Linear Algebra|Gilbert Strang|6th|2023|Wellesley-Cambridge Press|https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html||Selected sections on the author’s page|1
3|Mathematics|How to Prove It: A Structured Approach|Daniel J. Velleman|3rd|2019|Cambridge University Press||||1
4|Mathematics|Convex Optimization|Stephen Boyd; Lieven Vandenberghe|1st|2004|Cambridge University Press|https://web.stanford.edu/~boyd/cvxbook/|https://web.stanford.edu/~boyd/cvxbook/|PDF on the authors’ page|4
5|Mathematics|How to Solve It|George Pólya|2nd|1957|Princeton University Press||||1
6|Probability and Statistics|Introduction to Probability|Joseph K. Blitzstein; Jessica Hwang|2nd|2019|Chapman and Hall/CRC|https://projects.iq.harvard.edu/stat110/home|https://projects.iq.harvard.edu/stat110/home|Online version linked from the course page|2
7|Probability and Statistics|All of Statistics: A Concise Course in Statistical Inference|Larry Wasserman|1st|2004|Springer||||3
8|Probability and Statistics|Statistical Inference|George Casella; Roger L. Berger|2nd|2002|Duxbury||||4
9|Probability and Statistics|Statistical Rethinking: A Bayesian Course with Examples in R and Stan|Richard McElreath|2nd|2020|Chapman and Hall/CRC|https://xcelab.net/rm/|||3
10|Probability and Statistics|Bayesian Data Analysis|Andrew Gelman; John B. Carlin; Hal S. Stern; David B. Dunson; Aki Vehtari; Donald B. Rubin|3rd|2013|Chapman and Hall/CRC|https://sites.stat.columbia.edu/gelman/book/|https://sites.stat.columbia.edu/gelman/book/|PDF for non-commercial use|4
11|Probability and Statistics|Computer Age Statistical Inference: Algorithms, Evidence, and Data Science|Bradley Efron; Trevor Hastie|1st|2016|Cambridge University Press|https://hastie.su.domains/CASI/|https://hastie.su.domains/CASI/|PDF on the authors’ page|4
12|Research and Causal Inference|The Craft of Research|Wayne C. Booth; Gregory G. Colomb; Joseph M. Williams; Joseph Bizup; William T. FitzGerald|5th|2024|University of Chicago Press||||1
13|Research and Causal Inference|Causal Inference: What If|Miguel A. Hernán; James M. Robins|1st|2020|Chapman and Hall/CRC|https://miguelhernan.org/whatifbook|https://miguelhernan.org/whatifbook|PDF on the author’s page|3
14|Research and Causal Inference|The Book of Why: The New Science of Cause and Effect|Judea Pearl; Dana Mackenzie|1st|2018|Basic Books||||1
15|Research and Causal Inference|Causal Inference: The Mixtape|Scott Cunningham|1st|2021|Yale University Press|https://mixtape.scunning.com/|https://mixtape.scunning.com/|Complete online version|3
16|Research and Causal Inference|Mostly Harmless Econometrics: An Empiricist’s Companion|Joshua D. Angrist; Jörn-Steffen Pischke|1st|2009|Princeton University Press|https://www.mostlyharmlesseconometrics.com/|||4
17|Research and Causal Inference|Design and Analysis of Experiments|Douglas C. Montgomery|10th|2019|Wiley||||3
18|Research and Causal Inference|Writing Science: How to Write Papers That Get Cited and Proposals That Get Funded|Joshua Schimel|1st|2012|Oxford University Press||||2
19|Research and Causal Inference|The Scientist’s Guide to Writing|Stephen B. Heard|2nd|2022|Princeton University Press||||2
20|Machine Learning|An Introduction to Statistical Learning: with Applications in Python|Gareth James; Daniela Witten; Trevor Hastie; Robert Tibshirani; Jonathan Taylor|1st|2023|Springer|https://www.statlearning.com/|https://www.statlearning.com/|PDF on the authors’ page|2
21|Machine Learning|The Elements of Statistical Learning: Data Mining, Inference, and Prediction|Trevor Hastie; Robert Tibshirani; Jerome Friedman|2nd|2009|Springer|https://hastie.su.domains/ElemStatLearn/|https://hastie.su.domains/ElemStatLearn/|PDF on the authors’ page|4
22|Machine Learning|Probabilistic Machine Learning: An Introduction|Kevin P. Murphy|1st|2022|MIT Press|https://probml.github.io/pml-book/book1.html|https://probml.github.io/pml-book/book1.html|Draft PDF on the author’s page|4
23|Machine Learning|Probabilistic Machine Learning: Advanced Topics|Kevin P. Murphy|1st|2023|MIT Press|https://probml.github.io/pml-book/book2.html|https://probml.github.io/pml-book/book2.html|Draft PDF on the author’s page|5
24|Machine Learning|Understanding Machine Learning: From Theory to Algorithms|Shai Shalev-Shwartz; Shai Ben-David|1st|2014|Cambridge University Press|https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/|https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/|PDF for personal use|4
25|Artificial Intelligence|Artificial Intelligence: A Modern Approach|Stuart Russell; Peter Norvig|4th|2020|Pearson|https://aima.cs.berkeley.edu/|||2
26|Artificial Intelligence|Deep Learning|Ian Goodfellow; Yoshua Bengio; Aaron Courville|1st|2016|MIT Press|https://www.deeplearningbook.org/|https://www.deeplearningbook.org/|Complete online version|4
27|Artificial Intelligence|Dive into Deep Learning|Aston Zhang; Zachary C. Lipton; Mu Li; Alexander J. Smola|1st|2023|Cambridge University Press|https://d2l.ai/|https://d2l.ai/|Complete online version with code|3
28|Artificial Intelligence|Build a Large Language Model (From Scratch)|Sebastian Raschka|1st|2024|Manning|https://github.com/rasbt/LLMs-from-scratch||The code is free, the book is not|3
29|Artificial Intelligence|Reinforcement Learning: An Introduction|Richard S. Sutton; Andrew G. Barto|2nd|2018|MIT Press|http://incompleteideas.net/book/the-book-2nd.html|http://incompleteideas.net/book/the-book-2nd.html|PDF on the authors’ page|3
30|Artificial Intelligence|AI Engineering: Building Applications with Foundation Models|Chip Huyen|1st|2025|O’Reilly Media|https://github.com/chiphuyen/aie-book||Additional material is free, the book is not|3
31|Computer Science and Engineering|Introduction to Algorithms|Thomas H. Cormen; Charles E. Leiserson; Ronald L. Rivest; Clifford Stein|4th|2022|MIT Press||||3
32|Computer Science and Engineering|Fluent Python|Luciano Ramalho|2nd|2022|O’Reilly Media|https://www.fluentpython.com/|||3
33|Computer Science and Engineering|Designing Data-Intensive Applications|Martin Kleppmann|1st|2017|O’Reilly Media|https://dataintensive.net/|||3
34|Computer Science and Engineering|Fundamentals of Data Engineering|Joe Reis; Matt Housley|1st|2022|O’Reilly Media||||2
35|Computer Science and Engineering|Designing Machine Learning Systems|Chip Huyen|1st|2022|O’Reilly Media|https://github.com/chiphuyen/dmls-book||Additional material is free, the book is not|3
36|Computer Science and Engineering|Python for Data Analysis|Wes McKinney|3rd|2022|O’Reilly Media|https://wesmckinney.com/book/|https://wesmckinney.com/book/|Complete online version|1
37|Computer Science and Engineering|R for Data Science|Hadley Wickham; Mine Çetinkaya-Rundel; Garrett Grolemund|2nd|2023|O’Reilly Media|https://r4ds.hadley.nz/|https://r4ds.hadley.nz/|Complete online version|1
38|Computer Science and Engineering|Learning SQL|Alan Beaulieu|3rd|2020|O’Reilly Media||||1
39|Applied Scientific Research|Forecasting: Principles and Practice|Rob J. Hyndman; George Athanasopoulos|3rd|2021|OTexts|https://otexts.com/fpp3/|https://otexts.com/fpp3/|Complete online version|2
40|Applied Scientific Research|Survival Analysis: A Self-Learning Text|David G. Kleinbaum; Mitchel Klein|3rd|2012|Springer||||3
41|Applied Scientific Research|Introduction to Environmental Data Science|William W. Hsieh|1st|2023|Cambridge University Press||||3
42|Applied Scientific Research|Advances in Financial Machine Learning|Marcos López de Prado|1st|2018|Wiley||||4
43|Applied Scientific Research|The Visual Display of Quantitative Information|Edward R. Tufte|2nd|2001|Graphics Press|https://www.edwardtufte.com/|||1
44|Scientific Thinking and Philosophy|The Art of Doing Science and Engineering: Learning to Learn|Richard W. Hamming|New edition|2020|Stripe Press|https://press.stripe.com/the-art-of-doing-science-and-engineering|||2
45|Scientific Thinking and Philosophy|The Structure of Scientific Revolutions|Thomas S. Kuhn|4th|2012|University of Chicago Press||||2
46|Scientific Thinking and Philosophy|The Logic of Scientific Discovery|Karl Popper|Routledge Classics|2002|Routledge||||3
47|Scientific Thinking and Philosophy|The Beginning of Infinity: Explanations That Transform the World|David Deutsch|1st|2011|Viking||||2
48|Scientific Thinking and Philosophy|Calling Bullshit: The Art of Skepticism in a Data-Driven World|Carl T. Bergstrom; Jevin D. West|1st|2020|Random House|https://callingbullshit.org/||The course material is free, the book is not|1
49|Scientific Thinking and Philosophy|“Surely You’re Joking, Mr. Feynman!”: Adventures of a Curious Character|Richard P. Feynman|1st|1985|W. W. Norton||||1
"""
def _b(l):
    a=l.split("|"); return dict(n=int(a[0]),field=a[1],t=a[2],a=a[3].split("; "),ed=a[4],y=int(a[5]),pub=a[6],url=a[7],free=a[8],free_note=a[9],lv=int(a[10]))
BOOKS=[_b(l) for l in _B.strip().split("\n")]
assert [b["n"] for b in BOOKS]==list(range(1,50))
