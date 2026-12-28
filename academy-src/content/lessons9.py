"""The remaining lessons, sixth part: tests and power, experiments, the workbench, learning from examples, information. Same form as lessons8.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts8.py
L["s7"]=dict(
lead="Chance is generous. Ask it often enough, and it gives you a discovery. Whoever does not count how often he has asked will believe it.",
data=[],
understand=r'''
<h2>Eight cups of tea</h2>
<p>Around 1920, at an English research station, a lady refuses a cup of tea. The milk must go in first, she says. One can taste it. Nobody quite believes her. One of those present is Ronald Fisher, and he thinks about how to <b>find out</b>.</p>
<p>His plan: eight cups, four with the milk first and four with the tea first, in an order drawn by lot. She must name the four. Whoever only guesses has 70 ways to choose four cups of eight, and only one of them is right. So a guess gets all of them right in 1.4% of the cases.</p>
<p>This is the whole idea of a test. <b>Suppose there is nothing. How often would chance do as well as this?</b> If the answer is “hardly ever”, one begins to doubt the nothing.</p>
<h2>And if one asks twenty times?</h2>
<p>By custom, one calls a result remarkable if chance brings it in fewer than 5 of 100 cases. Now test twenty ideas that are all useless. Each has 5% to look useful. That at least one of them does happens in 64% of the cases. On average it is one in every twenty.</p>
[[sim:hunt]]
<h2>The other mistake</h2>
<p>One can also overlook something. If a true effect is small and the study is small, too, it stays hidden. The chance to notice an effect that is really there is called <b>power</b>. It must be planned before the first person is measured.</p>
<h2>Three things people get wrong</h2>
[[mis:“p = 0.03” means: with 3% probability it was chance.||It means: if there is nothing, chance does this well in 3% of the cases. How likely “nothing” is depends on what one knew before.
No significant difference, so no difference.||Perhaps the study was too small to see it.
A significant result is an important one.||It is one that is hard to explain by luck. It may still be tiny.]]''',
master=r'''
<h2>Deal the labels anew</h2>
<p>The tea needs no bell curve and no table. One only has to count what the lot could have done. The same works for any comparison: if the label means nothing, one may deal it anew. Tests like this one are called <b>nonparametric</b>, because they assume no particular shape of the data.</p>
[[eq:p=\frac{\text{ways as good as this, or better}}{\text{all ways}}||The p-value of the tea: 1 / 70.]]
[[code:s7_1||The tea, and two ways to work]]
<h2>A thousand ideas</h2>
<p>In a laboratory one does not test one gene, but thousands. There are two ways to be strict. The first one wants <b>no false alarm at all</b>: one divides the 5% by the number of tests. The second one allows a few, but only <b>as a share of what one finds</b>.</p>
[[eq:p_{(i)}\le\frac{i}{m}\,q||Sort the p-values. Find the last one below this rising line. It and all smaller ones count as found. Then on average at most the share q of them is false.]]
[[code:s7_2||1,000 ideas, 100 of them true]]
<p>Without a rule one finds 123 things, and 47 of them are nothing. With the strictest rule nothing is false, but 92 true ones are lost. The rule of Benjamini and Hochberg lies in between: 33 found, one of them false.</p>
<h2>What you must believe</h2>
<ul><li><b>You know how often you have asked.</b> Every idea that was tried counts, also the forgotten one.</li><li><b>The rule was there before the result.</b></li><li><b>The lot has really been drawn,</b> or the cases do not influence each other.</li></ul>
<h2>Exercises</h2>
[[ex:How likely is it that at least one of 14 useless ideas looks useful at the 5% level?||1 − 0.95¹⁴ = 51%.]]
[[ex:Ten cups, five of each kind. How often does a guess get all of them right?||There are 252 ways, so in 0.4% of the cases.]]
[[ex:Four p-values: 0.004, 0.020, 0.030, 0.400. Which ones count with q = 5%?||The lines are 0.0125, 0.025, 0.0375 and 0.05. The first three.]]''',
discover=r'''
<h2>The question</h2>
<p>If a study reports a result below 0.05, how likely is it that it is true? It is not 95%. It depends on two things that are hardly ever in the report: how many of the ideas in this field are true, and how large the studies are.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The field:</b> one idea in ten is true. That is not pessimistic for new ideas.</li><li><b>The effect:</b> 0.3 standard deviations, as is often found when people are studied.</li><li><b>Guess:</b> with 20 people in each group, how many of the reported discoveries are true?</li></ol>
[[code:s7_3||Two hundred thousand teams]]
<h2>Read the result carefully</h2>
<p>With 20 people in each group, a true effect is noticed in 16% of the studies. And of all results below 0.05, only 40% are true. Small studies do not only find less. What they find is <b>less often true</b>.</p>
<p>The last column is the strangest. The true effects that a small study finds look 2.6 times as large as they are. This must be so: with so few people, only an exaggerated effect gets over the bar. With 175 people in each group all three columns become reasonable.</p>
<h2>Try to break it</h2>
<ul><li>Let half of the ideas be true. How much better are the small studies now?</li><li>Let each team try five ways of calculating and report the best one. What happens to the second column?</li></ul>
<h2>Limits</h2>
<ul><li>Our world has only two kinds of ideas, true with 0.3 and false with exactly 0. In the real one there are all sizes.</li><li>That one idea in ten is true is an assumption. Nobody knows this number for a field.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Prepare eight cups for somebody who says that he can taste a difference. Write down beforehand what counts as a success.</li><li>Look for “significant” in a report in the news. How many comparisons were made in all?</li><li>Toss a coin ten times, and do that twenty times. Which of your series looks remarkable?</li></ol>''',
papers=["benjamini1995","ioannidis2005","button2013"],film=F("Eight cups of tea"),quiz="")

L["r5"]=dict(
lead="A doctor knows his patients. That is just the reason why he must not decide who gets the new medicine, if one wants to know whether it helps.",
data=[],
understand=r'''
<h2>The sealed envelope</h2>
<p>London, 1947. There is a new medicine against tuberculosis, streptomycin, and there is far too little of it. Who should get it? A doctor would choose with care. Perhaps the very ill, because they need it most. Perhaps those who still have a chance.</p>
<p>The statistician Austin Bradford Hill proposes something that sounds heartless. Numbered envelopes, closed. In each one a card, and the order of the cards comes from random numbers. Only when it is certain that a patient belongs in the study does one open the next envelope.</p>
<p>After six months, 4 of 55 patients with streptomycin had died, and 14 of 52 who had bed rest alone.</p>
<h2>Why the coin knows more than the doctor</h2>
<p>Whoever chooses, chooses <b>for a reason</b>. The reason then stands between the two groups, and nobody can say afterwards whether the medicine has worked or the reason. A coin has no reasons. It spreads everything evenly: age, illness, courage, and also what nobody has thought of.</p>
[[sim:locks]]
<h2>Three locks</h2>
<ul><li><b>Lot.</b> Chance decides who gets what.</li><li><b>Envelope.</b> Nobody knows the next lot before the patient has been accepted. Otherwise one sends a very ill person home “just today”.</li><li><b>Blindfold.</b> Neither the patient nor the one who judges knows who got what. Hope is a poor measuring instrument.</li></ul>
<h2>Three things people get wrong</h2>
[[mis:With experience one sees whether a treatment helps.||Doctors gave heart patients drugs that calmed an irregular heartbeat, and one could see on paper that it worked. In the trial of 1991, more people died with them than without.
Random is unfair.||As long as nobody knows what is better, it is the fairest way, and the only one that ends the not knowing.
The groups must be exactly alike.||They are alike on average. The rest is luck, and luck can be calculated.]]''',
master=r'''
<h2>What the coin balances</h2>
[[code:r5_1||A treatment that does nothing]]
<p>The doctor means well. He spares the very ill a hard treatment. So his treatment looks almost 8 points better, though it does nothing. The coin is right on average. In a single study it is off, too, but by a known amount, and it balances even the thing that nobody has measured.</p>
[[eq:E[\,\bar y_1-\bar y_0\,]=\text{effect}+\underbrace{\text{difference in who they are}}_{0\text{ if the coin decides}}||With a coin, the difference between the groups is right on average. Without it, a second term remains that one cannot see.]]
<h2>The envelopes, calculated again</h2>
[[code:r5_2||London, 1948]]
<p>The coin also gives the test, for free. If streptomycin did nothing, the same 18 people would have died in either group. Then only the envelopes decided where they lie. In fewer than 1 of 100 ways of dealing the envelopes are 4 or fewer of them in the first group. No bell curve is needed for that.</p>
<h2>What you must believe</h2>
<ul><li><b>All who were drawn are counted</b> in the group into which they were drawn, even if they stop.</li><li><b>One patient does not influence the other.</b> With infections or in a school class, draw whole groups.</li><li><b>The people in the study are like those for whom it is meant.</b> The lot does not see to that.</li></ul>
<h2>Exercises</h2>
[[ex:Of 200 people 30 fall ill without and 18 with a vaccine, 100 in each group. By how much does the risk fall?||From 30% to 18%: 12 points, or 40% of the risk.]]
[[ex:How many must be treated in the last exercise so that one illness fewer occurs?||1 / 0.12, that is between 8 and 9.]]
[[ex:Six patients, three of each kind. How many ways are there to deal them?||20. So even the clearest result has p = 1/20.]]''',
discover=r'''
<h2>The question</h2>
<p>Is it enough to toss a coin? We take a treatment that does nothing at all. The coin is tossed correctly every time. Then we leave the other two locks open, one after the other.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Without the envelope:</b> the doctor sees the next lot. If it is the new treatment and the patient is very ill, he sometimes sends him away.</li><li><b>Without the blindfold:</b> of those who were not cured in the new group, a few are called “cured” after all, 8 of 100.</li><li><b>Guess:</b> how often will the study report a success that is none?</li></ol>
[[code:r5_3||The coin with and without its locks]]
<h2>Read the result carefully</h2>
<p>With all three locks, 2 to 3 of 100 trials report a success. That is the luck that one has allowed. If only the envelope is missing, it is four times as many. If both are missing, it is one in five. And in every one of these reports one may truthfully write: “The patients were assigned at random.”</p>
<p>This is not only a game. In 1995 four researchers compared 250 trials. Where the envelope was missing, the odds ratios were exaggerated by 41%. Where it was not blind, by 17%.</p>
<h2>Try to break it</h2>
<ul><li>Take ten times as many patients. Does this help against the open locks?</li><li>Let the doctor send only the healthiest of the other group away. In which direction does the result move now?</li></ul>
<h2>Limits</h2>
<ul><li>How often a doctor cheats, and how much hope adds, we have invented. The 41% and the 17% are measured, but in trials from one field of medicine.</li><li>The trial of 1948 was not blind. Nobody wanted to give injections without a purpose four times a day for months. Therefore the X-ray pictures were judged by doctors who did not know the group.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Does your coffee keep you awake? Plan an experiment with yourself: who tosses the coin, who fills the cup, and who looks at the clock?</li><li>Find a study on a medicine in the news. Which of the three locks does the report mention?</li><li>You want to test a new way of teaching in one school. What do you draw by lot: pupils, classes or schools?</li></ol>''',
papers=["mrc1948","echt1991","schulz1995"],film=F("The sealed envelope"),quiz="")

L["c8"]=dict(
lead="Your work is finished when a stranger can repeat it without asking you. The stranger is often you, two years later.",
data=[],
understand=r'''
<h2>A stranger at your desk</h2>
<p>Somebody finds your result interesting. She downloads your files, opens the program and starts it. What happens?</p>
<p>For more than 9,000 programs that researchers had published together with their papers, others tried just this. <b>74% of them stopped with an error.</b> A file was missing, a package had a new version, or a path led to a folder that exists only on the computer of the author.</p>
<p>Hardly any of these people had been careless. Their programs had run, on their own computers, on that day.</p>
[[sim:stranger]]
<h2>Four things on the bench</h2>
<ul><li><b>A memory.</b> Git keeps every version of every file, with a date and a reason. No more “final_new_2”.</li><li><b>A language for instructions.</b> What you click, nobody can repeat. What you type can be written down and sent.</li><li><b>A list of the tools.</b> Which programs, in which versions.</li><li><b>One button.</b> A single command that makes the result out of the raw data.</li></ul>
<h2>What a version is</h2>
<p>Git calculates a <b>fingerprint</b> from the content. A single changed letter gives another fingerprint. Each version also contains the fingerprint of the one before it. So nobody can quietly change the past: all later fingerprints would no longer fit.</p>
<h2>Three things people get wrong</h2>
[[mis:It runs on my computer.||That is where the test begins, and not where it ends.
Git is a backup.||It is a diary with reasons. A backup only knows what was there yesterday.
I will tidy up when the paper is finished.||Then you no longer know which of the seven files was the right one.]]''',
master=r'''
<h2>Git in twenty lines</h2>
<p>The fingerprint is a <b>hash</b>: a calculation that turns any text into 40 signs, always the same ones for the same text. The first line of the output is the one that the real Git gives for this file. You can try it: <code>echo "hello world" | git hash-object --stdin</code>.</p>
[[eq:h_n=H(\text{files}_n,\ h_{n-1})||The fingerprint of a version is calculated from its files and from the fingerprint before it. So the last one vouches for the whole history.]]
[[code:c8_1||Fingerprints and a history]]
<h2>Small tools and a pipe</h2>
<p>The programs of the command line are fifty years old and do one thing each. <code>grep</code> keeps lines, <code>cut</code> takes a column, <code>sort</code> sorts, <code>uniq</code> counts neighbours that are equal. The sign <code>|</code> leads the output of one into the next.</p>
[[code:c8_2||Which part fails most often?]]
<p>Such a line is short, and it is a complete record. The second part of the output shows a classic trap: <code>uniq</code> only looks at neighbours. Without <code>sort</code> it does not complain, and it is wrong.</p>
<h2>What you must believe</h2>
<ul><li><b>Raw data are never changed.</b> Every correction is a line in a program.</li><li><b>Nothing happens by hand</b> between the data and the figure. Or it is written down.</li><li><b>Passwords and private data do not belong in the history.</b> It does not forget.</li></ul>
<h2>Exercises</h2>
[[ex:You need 20 packages. Each one breaks something in a year with 2%. How likely is it that your program still runs after a year?||0.98²⁰ = 67%.]]
[[ex:A result was right in version 1 and is wrong in version 1,000. How many versions must you test to find the one that broke it?||About 10, if you always take the middle. Git has a command for that: <code>git bisect</code>.]]
[[ex:What does <code>sort names.txt | uniq | wc -l</code> tell you?||How many different names there are. <code>wc -l</code> counts lines.]]''',
discover=r'''
<h2>The question</h2>
<p>The stranger has your program, and it runs. Does she get the same number? Where do small differences come from, and which of them matter?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What does “the same” mean?</b> Every digit, or the digits that you report?</li><li><b>What is allowed to be different?</b> The computer, yes. The order of the rows? The version of a library?</li><li><b>Guess:</b> two well-known libraries calculate the standard deviation of six numbers. Do they agree?</li></ol>
[[code:c8_3||Four ways to get another number]]
<h2>Read the result carefully</h2>
<p>9.04 and 9.90, and both are right. One library divides by the number of values, the other one by the number less one. Whoever writes only “standard deviation” has not said which one. This is the most dangerous kind of difference, because no error appears.</p>
<p>The second kind is harmless. If one adds in another order, the last digit changes, and with it the whole fingerprint. After rounding they agree again. So compare numbers with a tolerance, and files with fingerprints.</p>
<p>The third one, chance, is tamed by a <b>seed</b>. The fourth one, time, is tamed by a list of versions: 60 packages that each break something with 3% a year survive five years practically never.</p>
<h2>Try to break it</h2>
<ul><li>Round to 12 places instead of 3. Do the two sums still agree?</li><li>How rarely may a package break something so that 60 of them last five years with 90%?</li></ul>
<h2>Limits</h2>
<ul><li>The 3% a year are an assumption. Some packages change every month, others not for ten years.</li><li>A result that can be repeated is not therefore right. The same mistake can be repeated perfectly.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Give a friend a folder with an old piece of work of yours. Say nothing. After how many minutes does he ask the first question?</li><li>Write down every click between your data and your last figure. How many are there?</li><li>Look at the page of a program that you use. How many other packages does it need?</li></ol>''',
papers=["trisovic2022","pimentel2021","sandve2013"],film=F("A stranger at your desk"),quiz="")

L["d4"]=dict(
lead="Learning from examples means betting that tomorrow is made of the same stuff as yesterday. Mostly this is a good bet. One should know that it is one.",
data=[],
understand=r'''
<h2>The thousand and first morning</h2>
<p>A chicken lives on a farm. Every morning a man comes and brings grain. The chicken is careful. It collects examples: on Mondays, in rain, in winter. After a thousand mornings it is quite sure. On the next morning the man wrings its neck.</p>
<p>The philosopher Bertrand Russell told this story in 1912. The chicken had made no mistake in counting. It lacked something that is not in the counts: a reason why tomorrow should be like yesterday.</p>
<h2>What a machine learns from</h2>
<p>It gets <b>examples with answers</b>: flats and their rents, mails and whether they were spam. It looks for a rule that fits them. If the answer is a number, one calls it <b>regression</b>, if it is a kind, <b>classification</b>.</p>
<p>The simplest rule of all needs no formula: look for the most similar cases, and do as they did.</p>
[[sim:neighbours]]
<h2>Learning by heart is not learning</h2>
<p>A rule can be right in every old case, because it has simply remembered them all. That is worth nothing. What counts is the case that it has <b>never seen</b>. The distance between the two is the price of learning by heart.</p>
<h2>Three things people get wrong</h2>
[[mis:The model fits the data perfectly, so it is good.||A list of all answers fits perfectly, too.
The more flexible, the better.||A flexible rule also learns the accidents. How much it can bear depends on how many examples there are.
With enough data every forecast comes true.||Only as long as the world stays the one from which the data come.]]''',
master=r'''
<h2>Ask the neighbours</h2>
[[eq:\hat y(x)=\frac1k\sum_{i\in N_k(x)}y_i||Take the k most similar old cases. For a number, take their mean. For a yes or no, let them vote.]]
[[code:d4_1||Rents, once as a number and once as a kind]]
<p>Always compare with the simplest thing that one could do: always say the mean, always say the more frequent answer. The straight formula halves the error. Asking ten neighbours halves it once more, because the price of being central depends on the size, and a sum of two terms cannot say that.</p>
<h2>How many neighbours?</h2>
[[code:d4_2||From one neighbour to all]]
<p>With one neighbour, the rule is right in 100% of the old cases and in 72% of the new ones. It has also learned the exceptions. With all neighbours it says the same everywhere and is a coin. In between lies the good range. One cannot recognise it by the first column. It only shows in new cases.</p>
[[eq:\text{error on new cases}=\text{error on old cases}+\text{gap}||The gap grows with the freedom of the rule, and shrinks with the number of examples.]]
<h2>What you must believe</h2>
<ul><li><b>The new cases come from the same world</b> as the old ones. No calculation can test this from the old cases alone.</li><li><b>The examples have not influenced each other,</b> and they were not chosen by the answer.</li><li><b>Similar cases have similar answers,</b> in the sense of “similar” that you have chosen.</li></ul>
<h2>Exercises</h2>
[[ex:The three nearest flats cost 700, 820 and 760. What do you forecast?||Their mean: 760.]]
[[ex:Right in 99% of the old and 81% of the new cases. The best possible is 85%. How large is the gap, and how much can still be gained?||The gap is 18 points. At most 4 points can be gained.]]
[[ex:In 10% of the cases the answer does not keep to any rule. With a lot of data, how often is a single neighbour wrong?||If either of the two, and not both, is an exception: 2 · 0.1 · 0.9 = 18%.]]''',
discover=r'''
<h2>The question</h2>
<p>Why should a rule that fits yesterday be right tomorrow at all? There is an answer in one formula. It has a condition, though, and that is the one which the chicken did not know.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>First world:</b> there is nothing to learn. All rules are coins. We try many of them and take the best.</li><li><b>Second world:</b> there is a true border, and we have learned it well. Then it moves.</li><li><b>Guess:</b> how good does the best of 100,000 coins look on 50 old cases?</li></ol>
[[eq:\text{gap}\le\sqrt{\frac{\ln(2M/\delta)}{2n}}||M is the number of rules one could choose from, n the number of examples. With probability 1 − δ, no rule at all looks better than it is by more than this.]]
[[code:d4_3||The luck of the best rule]]
<h2>Read the result carefully</h2>
<p>80% right, and it is a coin. Whoever may choose among many rules and has few examples will find a good-looking one. With 5,000 examples the same luck shrinks to 53%. Therefore one can learn at all: the examples grow, and the number of rules stands under a logarithm.</p>
<p>The lower part shows the condition. The formula speaks about new cases <b>from the same world</b>. If the border moves, the rule falls from 85% to 64%, and no number from yesterday had warned of it.</p>
<h2>Try to break it</h2>
<ul><li>A million rules, 500 examples. How much does the bound grow?</li><li>Learn from the last 200 cases of a moving world instead of from all 1,000. When is that better?</li></ul>
<h2>Limits</h2>
<ul><li>The bound counts rules. A neural network could choose among so many that it says nothing at all. Such networks can even learn random answers by heart, and are good with real ones. Why, is still being studied.</li><li>In our worlds one knows the truth. In the real one there are only further examples.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Forecast for a week when the bus will come, only from the days before. How far off are you?</li><li>Which of your habits would have to change so that the suggestions of an app become useless?</li><li>Write down a rule that has always been true in your life. What is the reason behind it, and could it end?</li></ol>''',
papers=["valiant1984","cover1967","zhang2021"],film=F("The thousand and first morning"),quiz="")

L["m12"]=dict(
lead="News is what you did not expect. This can be measured, and in the same unit as the memory of a computer.",
data=[],
understand=r'''
<h2>The printer’s drawers</h2>
<p>New Jersey, around 1838. Alfred Vail is building a telegraph with Samuel Morse, and each letter is to get a sign of dots and dashes. Which letter deserves the shortest one? One could count for weeks. Vail, so the story goes, went to the newspaper office of his town and looked into the type cases. A printer knows how many pieces of each letter he needs. The drawer of the e was the fullest.</p>
<p>So the e became a single dot. Without a theory, somebody had used an idea that was only written down a hundred years later: <b>what is frequent should be short.</b></p>
<h2>Surprise, in bits</h2>
<p>In 1948 Claude Shannon turned this into a measure. How much does a message tell you? As much as it surprises you. That the sun rises tells you nothing. A toss of a coin tells you 1 <b>bit</b>, the answer to one yes or no question. Something with a chance of 1 in 8 tells you 3 bits, because one needs three such questions to find it.</p>
[[sim:bits]]
<h2>Entropy: the surprise on average</h2>
<p>If one day is like the other, you learn little from the weather report. Where everything is possible, you learn much. The average surprise is called <b>entropy</b>. It says how many yes or no questions one needs, if one asks as cleverly as possible.</p>
<h2>The price of a wrong belief</h2>
<p>Whoever packs for the desert and lives at the coast is surprised every day. The extra surprise that comes only from the false expectation is called <b>KL divergence</b>, after Kullback and Leibler. It is never negative. No belief is better than the true one.</p>
<h2>Three things people get wrong</h2>
[[mis:Much information means much knowledge.||Here it means much surprise. Pure noise is full of it.
A rare event contributes much to entropy.||It surprises a lot, but seldom. In the mean it hardly counts.
KL divergence is a distance.||It depends on the direction. Expecting the desert at the coast costs more than the other way round.]]''',
master=r'''
<h2>From a chance to a length</h2>
[[eq:h(x)=-\log_2 p(x),\qquad H(p)=-\sum_x p(x)\log_2p(x)||The surprise of an event, and its average. Half the probability is one bit more.]]
[[code:m12_1||The letters of this academy]]
<p>We have counted our own lessons, a good 200,000 letters. If all were equally frequent, a letter would need 4.70 bits. As they really are, 4.16. And this is not only a limit: the procedure of David Huffman, a student, from 1952 needs 4.18 questions for each letter. It works from the bottom: join the two rarest again and again.</p>
<h2>Believing something else</h2>
[[eq:D(p\,\|\,q)=\sum_x p(x)\log_2\frac{p(x)}{q(x)}\ \ge0||The world is p and you believe q. So many bits you waste on average with each message.]]
[[code:m12_2||The weather, and what one believes about it]]
<p>At the coast, the belief “desert” costs 2.28 bits a day. The other way round it is 1.44. The same number has a second meaning: it is the speed at which the facts unmask a wrong belief. After four or five days at the coast, the odds are a thousand to one against the desert.</p>
<p>A language model is trained in just this way. One makes the surprise about the next word as small as possible. This is called <b>cross-entropy</b>: the entropy plus the KL divergence.</p>
<h2>What you must believe</h2>
<ul><li><b>The probabilities are right.</b> All lengths depend on them.</li><li><b>The letters are independent.</b> In real texts they are not: after a q comes a u. Shannon estimated that English, with everything one can guess from the text before, carries only about one bit for each letter.</li><li><b>Whatever counts as possible gets a chance above zero.</b> Whoever says “never” and is wrong is infinitely surprised.</li></ul>
<h2>Exercises</h2>
[[ex:How many bits does a throw of a fair die with 8 sides carry?||3.]]
[[ex:Four kinds with the probabilities 1/2, 1/4, 1/8, 1/8. What is the entropy?||1/2 · 1 + 1/4 · 2 + 1/8 · 3 + 1/8 · 3 = 1.75 bits.]]
[[ex:You need 2 questions for each of the four kinds of the last exercise. What is wasted?||0.25 bits. This is the KL divergence from “all equally likely”.]]''',
discover=r'''
<h2>The question</h2>
<p>How good was the alphabet of the telegraph? It was made with a look into a drawer. We can calculate how good it could have been.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What costs?</b> Time. A dot lasts one unit, a dash three. The gaps count, too.</li><li><b>Which alphabet?</b> The international one of today. It is a little different from the first American one.</li><li><b>Which letters?</b> Those of our own lessons. Another text would give slightly different numbers.</li><li><b>Guess:</b> how much time could still be saved, if one were allowed to deal the same 26 signs anew?</li></ol>
[[code:m12_3||Dots, dashes and the best that can be had]]
<h2>Read the result carefully</h2>
<p>Dealt by lot, a letter would last 11.2 units. The alphabet needs 9.0. The best way to deal these signs needs 8.6. So the look into the drawer has brought more than four fifths of what could be had. The o is the most expensive mistake: it is the fourth most frequent letter and has three dashes. In the first American alphabet it had only two dots.</p>
<p>There is also a limit that no other choice of letters can pass. With these 26 signs one unit of time can carry at most 0.501 bits. The alphabet carries 0.460, which is 92%.</p>
<h2>Try to break it</h2>
<ul><li>Which two signs would you exchange first? How much does a single exchange save?</li><li>Count the letters of a text in another language. Does the alphabet fit it better or worse?</li></ul>
<h2>Limits</h2>
<ul><li>The story of the type cases was written down long afterwards. That the shortest signs belong to the frequent letters can be seen in the alphabet itself.</li><li>A good code must also be easy to learn and hard to mishear. This is not in our calculation.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Cover a line of a book and guess letter by letter. How many can you guess at once? Shannon did just that with a volunteer.</li><li>Play “twenty questions”. How many things can one tell apart with twenty questions?</li><li>Pack a file with a zip program: a text, a photo, a file with random signs. Which one becomes smaller, and why?</li></ol>''',
papers=["shannon1948","shannon1951","kullback1951"],film=F("The printer’s drawers"),quiz="")
