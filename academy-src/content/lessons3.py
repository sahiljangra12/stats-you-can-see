"""Nine more lessons, a second one for each school. Same form as lessons.py: formulas between $ signs, [[...]] blocks filled in by build.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts2.py
L["m7"]=dict(
lead="Every table of numbers is a pile of simple layers. The first layer carries the most, the last ones almost nothing. Keep a few and the table still looks like itself. Sometimes it even looks better.",
data=["picture.csv"],
understand=r'''
<h2>A flag in two lists</h2>
<p>Think of a chequered tablecloth with 100 by 100 squares. To describe it you do not need 10,000 numbers. One list says how dark each column is, another how dark each row is, and every square is the product of the two. 200 numbers are enough.</p>
<p>Such a table is called a <b>layer</b>. In a layer, all rows are multiples of one single row. It is the simplest pattern a table can have.</p>
<h2>Every table is a pile of layers</h2>
<p>A photograph is not a tablecloth. But put a second layer on top of the first, then a third, and something surprising happens: with enough of them you get <b>every</b> table exactly. The singular value decomposition, SVD for short, finds these layers and sorts them by strength.</p>
[[sim:svd]]
<p>The strong layers hold what many rows have in common: sky above, ground below. The weak ones hold details, and at the very end only grain.</p>
<h2>Throwing away on purpose</h2>
<ul><li><b>Pictures.</b> A few strong layers show what is in it.</li><li><b>Taste.</b> A table of people and films is almost a pile of two or three layers. That is how one guesses what you will like.</li><li><b>Words.</b> The lesson about embeddings keeps 20 layers of a table with 600 columns, and the meaning becomes clearer.</li></ul>
<h2>Three things people get wrong</h2>
[[mis:Fewer layers always mean a worse picture.||Of a perfect picture, yes. A noisy one gets better first, because the grain sits in the weak layers.
A layer is a thing in the world, such as “the sky”.||It is a pattern of rows and columns. Sometimes it has a meaning, often it is a mixture.
95% of the sum of squares means that 95% of the picture is there.||The mean brightness alone can give that. Look at the picture, not only at the percentage.]]''',
master=r'''
<h2>Three moves</h2>
<p>An eigenvector keeps its direction. But most tables are not square, and a matrix with 144 columns and 96 rows sends arrows into another space. There nothing can keep its direction. So ask for less: which directions, at right angles to each other, are still at right angles <b>afterwards</b>? They always exist.</p>
[[eq:A=U\,\Sigma\,V^{\mathsf T}=\sum_{i} \sigma_i\,u_i v_i^{\mathsf T}||Turn, stretch, turn. Or: a sum of layers, each made of one column, one row and one strength.]]
[[sym:v_i||a direction among the columns. All of them are at right angles and have length 1
u_i||where this direction arrives among the rows, again length 1
\sigma_i||the singular value: how much this direction is stretched. Sorted, and never negative]]
[[code:m7_1||A small table taken apart]]
<p>One layer says only that everybody likes everything a little. The second one separates Ana and Ben from Cem and Dora. With two of four layers the mean error is 0.47 on a scale from 0 to 10.</p>
<h2>What this has to do with eigenvectors</h2>
<p>Multiply $A^{\mathsf T}A$ and the $U$ disappears, because $U^{\mathsf T}U$ is the identity:</p>
[[eq:A^{\mathsf T}A=V\,\Sigma^2\,V^{\mathsf T}||The directions v are the eigenvectors of A transposed times A, and the eigenvalues are the squared strengths.]]
<p>A principal component analysis is nothing else: subtract the mean of each column first, then take the SVD.</p>
<h2>The best there is</h2>
<p>Keep only the $k$ strongest layers and call the result $A_k$. In 1936 Eckart and Young showed that no other table made of $k$ layers comes closer to $A$, if closeness is measured by the sum of squared differences. The error is known before you look:</p>
[[eq:\lVert A-A_k\rVert=\sqrt{\sigma_{k+1}^2+\sigma_{k+2}^2+\dots}||The error is the length of what you left out.]]
[[code:m7_2||How much of a picture is needed?]]
<p>One layer already holds 94.9% of the sum of squares and shows nothing but bright and dark bands. Twenty layers need 35% of the numbers and are wrong by about 6 of 255 steps of grey. With all 96 layers you store <b>more</b> than the picture has. So this is a way to understand, and rarely the best way to make files small.</p>
<h2>What you must believe</h2>
<ul><li><b>Squares are the right measure.</b> The eye sees edges, not sums of squares.</li><li><b>Columns can be compared.</b> If one is in grams and one in metres, the grams win. Bring them to one scale first.</li><li><b>Straight patterns.</b> Layers are products of lists. A pattern on a curve needs many of them.</li></ul>
<h2>Exercises</h2>
[[ex:How many numbers do you need for k layers of a table with 1,000 rows and 500 columns, and for which k do you save nothing?||1,000 + 500 + 1 = 1,501 for each layer, against 500,000 in the table. From k = 334 on you save nothing.]]
[[ex:The singular values are 6, 3 and 2. What share of the sum of squares do two layers hold, and how large is the error?||The squares are 36, 9 and 4, together 49. Two layers hold 45/49 = 92%. The error is 2.]]
[[ex:A picture shows a single diagonal line, white on black. Why is it hard for the SVD?||Every row is different, and no row is a multiple of another. All layers are equally strong. Turned to a horizontal line it would need one.]]''',
discover=r'''
<h2>The question</h2>
<p>If the weak layers hold mostly grain, can throwing away <b>repair</b> a picture? We take the picture from above, add noise to every pixel, and keep only some layers of the spoiled one. Because we know the original, we can measure whether the result is closer to the truth.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Measure against what?</b> Against the original, not against the noisy picture. Against the noisy one, more layers always look better.</li><li><b>What do you expect?</b> A valley: too few layers lose the picture, too many bring back the grain.</li><li><b>Could one choose without the original?</b> That is the interesting part, because in real life nobody has it.</li></ol>
[[code:m7_3||Repair by leaving out]]
<h2>Read the result carefully</h2>
<p>The noise makes a typical error of 25 steps. With 12 layers it falls to 16. So 84 of 96 layers can go, and the picture gets <b>better</b>. With 5 it is already better than the noisy one.</p>
<p>And the choice without the original? Pure noise of this size makes layers up to a strength of about 545. A rule of thumb gives this number from the size of the table alone: the noise times $\sqrt{96}+\sqrt{144}$. Fourteen layers of the spoiled picture are stronger. That is close to the best number, and we did not have to look at the truth.</p>
<h2>Try to break it</h2>
<ul><li>Change the noise from 25 to 5 and to 60. How does the best number of layers move?</li><li>The noise here is the same everywhere and independent. Give every tenth row the same mistake. What do the layers make of it?</li></ul>
<h2>Limits</h2>
<ul><li>One picture, one kind of noise. It is a drawing from our own film, 96 by 144 pixels.</li><li>In real pictures one does not know the size of the noise either, and has to estimate it.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a picture of your own, a face and a piece of woven cloth. Which needs more layers? Guess first.</li><li>Take any table with many columns that you use at work. Bring the columns to one scale and look at the strengths. After how many does the curve become flat?</li><li>Read how Turk and Pentland described faces in 1991. What is a layer there?</li></ol>''',
papers=["eckart1936","turk1991"],film=F("The loud and the quiet"),quiz="")

L["s10"]=dict(
lead="Some questions have an answer and no formula. Then you can still play. Shuffle, look, count, and do it again. In 1946 a sick man with a pack of cards had this thought, and today much of science calculates that way.",
data=[],
understand=r'''
<h2>A man, a bed and a game of cards</h2>
<p>In 1946 the mathematician Stanisław Ulam was recovering from an illness and played solitaire. How often does such a game come out? He tried to calculate it, and gave up. Then he thought: would it not be simpler to play a hundred games and count?</p>
<p>That is the whole <b>Monte Carlo method</b>. Do not solve the question. Imitate it with chance, many times, and count.</p>
<h2>How good is counting?</h2>
<p>The more often you play, the closer you get, but slowly: for one more digit you need a hundred times as many games. It does not matter how complicated the game is. That is the surprising strength of the method.</p>
<h2>When you cannot even shuffle</h2>
<p>Often one knows only which of two situations is more likely, and by how much, but cannot draw from all of them. Then one <b>walks</b>. Imagine a row of islands. A traveller wants to spend his days so that he is on each island in proportion to its people. He does not know how many people live in all of them together. He only asks: how many here, and how many next door?</p>
<ul><li>If there are more next door, he goes.</li><li>If there are fewer, he goes only sometimes. With half as many people, in half of the cases.</li></ul>
<p>That is enough. In the long run his diary shows every island in the right proportion.</p>
[[sim:walk]]
<h2>Three things people get wrong</h2>
[[mis:Random numbers give random answers.||Single games do. The share of many games is as firm as you want to pay for.
A long walk is a good walk.||Only if it has been everywhere. Someone who never crosses the valley reports with great confidence from one half of the world.
Walking uphill only would be faster.||Then you find the top and nothing else. The question was how much there is of everything.]]''',
master=r'''
<h2>Why counting works</h2>
<p>Every answer that is a mean of something, $E[f(X)]$, can be replaced by a mean over draws:</p>
[[eq:E[f(X)]\approx\frac1n\sum_{i=1}^{n}f(x_i),\qquad \text{error}\approx\frac{\sigma}{\sqrt n}||Draw n times, take the mean. The error shrinks with the square root of n.]]
[[code:s10_1||A question about cards that is hard to solve with paper]]
<p>In 95.4% of all shuffled packs, two cards of the same rank lie side by side somewhere. Few people would bet on that. The check at the end uses a question whose answer is known, $1/e=0.3679$. Always do this: test the machine on something you know.</p>
<h2>From the walk to Bayes</h2>
<p>By Bayes’ rule, what you believe after seeing data is</p>
[[eq:p(\theta\mid y)=\frac{p(y\mid\theta)\,p(\theta)}{\int p(y\mid\theta)\,p(\theta)\,d\theta}||How well each value explains the data, times what you thought before, divided by the total over all values.]]
<p>The upper part is easy. The total below is an integral over everything that is possible, and with twenty unknowns nobody can calculate it. But look at the traveller: he needs only a <b>ratio</b> of two heights, and there the total cancels.</p>
[[eq:\alpha=\min\!\Big(1,\frac{p(\theta')}{p(\theta)}\Big)||Go to the proposed place with this chance. Otherwise stay, and count the day here once more.]]
<h2>Why it is right</h2>
<p>Take two neighbours with heights $h_1\lt h_2$. From 1 to 2 the traveller always goes. From 2 to 1 he goes with the chance $h_1/h_2$. If his days are already shared in the proportion $h_1:h_2$, then the traffic is $h_1\cdot1$ in one direction and $h_2\cdot h_1/h_2=h_1$ in the other. Equal traffic, so nothing changes any more. This is called <b>detailed balance</b>.</p>
[[code:s10_2||Seven islands]]
<p>After 50 days the diary is still full of the place where the walk began. Such first days are thrown away.</p>
<h2>What you must believe</h2>
<ul><li><b>The walk can reach everything,</b> and it has done so. Start several walks in different places and compare.</li><li><b>Neighbouring days resemble each other.</b> 10,000 steps are worth fewer than 10,000 independent draws.</li><li><b>The model is right.</b> The walk answers exactly the question you put into it, also a wrong one.</li></ul>
<h2>Exercises</h2>
[[ex:You estimate a share near 50% from 400 games. How large is the error, and how many games do you need for an error of 0.5 points?||√(0.5·0.5/400) = 2.5 points. For a fifth of it you need 25 times as many games: 10,000.]]
[[ex:The traveller is on an island with 6,000 people. Next door there are 1,500. What does he do?||He goes with the chance 1,500/6,000 = 25%. Otherwise he stays, and the day counts again for the big island.]]
[[ex:Why may one leave out the total under the fraction in Bayes’ rule?||It is the same for every value of θ. In the ratio of two values it cancels.]]''',
discover=r'''
<h2>The question</h2>
<p>Eight American schools offered the same kind of coaching for a test, and in each school an experiment measured the effect. School A reported 28 points, school C reported −3. Is the coaching in A so much better? The numbers are from Rubin’s paper of 1981.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Two extreme answers.</b> Believe each school alone, or throw all into one pot. The first ignores that they did the same thing. The second forbids any difference.</li><li><b>The third way.</b> The schools differ, but how much is itself unknown, and the data may tell. That is a <b>hierarchical model</b>.</li><li><b>What would surprise you?</b> If A stayed at 28.</li></ol>
[[code:s10_3||Eight schools that learn from each other]]
<h2>Read the result carefully</h2>
<p>School A falls from 28 to about 12, and C rises from −3 to about 6. Nobody told the method to do this. The errors are large, between 9 and 18 points, so a spread like this can appear even if all schools are alike. A measurement with a large error leans on the others.</p>
<p>The chance that A is really better than C is about 0.69. With the raw numbers one would have been far more certain, and far more often wrong.</p>
<h2>Try to break it</h2>
<ul><li>Give school A a standard error of 3 instead of 15. How far does it fall now?</li><li>Start the walk at tau = 50, or throw away nothing at the beginning. Which numbers change?</li></ul>
<h2>Limits</h2>
<ul><li>Eight schools say little about how much schools differ. The prior for tau matters here, and we chose a flat one.</li><li>The errors are treated as known. They were estimated too.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Where do you compare small units: shops, teams, doctors? Which of them stand at the top and at the bottom, and how large are they?</li><li>Invent a card game with a simple rule. Guess how often it can be won. Then let the machine play it 10,000 times.</li><li>Read the short history by Robert and Casella. Why did it take so long until statisticians used the method?</li></ol>''',
papers=["hastings1970","rubin1981","robert2011"],film=F("A hundred games"),quiz="")

L["r10"]=dict(
lead="A state changes its form, and afterwards more people sign, or fewer. Was it the form? Something is always changing anyway. The trick is to look at the neighbours who changed nothing, and to subtract twice.",
data=["donors.csv"],
understand=r'''
<h2>The question at the counter</h2>
<p>You renew your driving licence. Near the end somebody asks whether you want to become an organ donor. In California, until the summer of 2011, you could simply leave the question unanswered. From July 2011 on you had to choose: “yes, add my name” or “I do not wish to register at this time”. The idea was sensible. Many people are in favour of donating and only forget to say so.</p>
<p>What happened? Before the change 27.1% signed up, afterwards 26.3%. A little less. So the form did almost nothing?</p>
<h2>What would have happened anyway</h2>
<p>That is not the question. The question is how many <b>would have</b> signed up without the new form. Nobody can see that. But 26 other states had the same six quarters and kept their forms. There the share rose by 1.4 points. If California had risen like them, it would have ended 2.2 points higher than it did.</p>
[[table:Share of people who signed up, in percent, mean of three quarters||State|Before|After|Change||California|27.13|26.28|−0.85||26 others|44.49|45.89|+1.39||Difference of the changes, before rounding| | |−2.25]]
<p>Subtract before from after. Then subtract the change of the others. That is why it is called <b>difference in differences</b>.</p>
[[sim:did]]
<h2>It does not matter that they differ</h2>
<p>In the other states far more people sign up, 45 of 100 instead of 27. That is no problem. What does not change cancels in the first subtraction. What changes for everybody cancels in the second. Only one thing remains, besides the form: whatever changed in California <b>alone</b> and at the same time.</p>
<h2>Three things people get wrong</h2>
[[mis:The two sides must be alike.||They must <b>move</b> alike. Their levels may differ as much as they like.
Before and after is enough if the change is sudden.||The world also changes suddenly. The comparison tells you whether it did.
Two groups and many people give a sure answer.||There is one California. A million signatures do not make two of it.]]''',
master=r'''
<h2>Twice subtracted</h2>
[[eq:\hat\delta=(\bar y_{C,\text{after}}-\bar y_{C,\text{before}})-(\bar y_{O,\text{after}}-\bar y_{O,\text{before}})||The change where something happened, minus the change where nothing happened.]]
[[code:r10_1||Four numbers and one result]]
<h2>The same as a model</h2>
<p>Give every state $s$ its own level and every quarter $t$ its own push that hits all states alike:</p>
[[eq:y_{st}=\alpha_s+\gamma_t+\delta\,D_{st}+\varepsilon_{st}||A level for the state, a push for the quarter, the effect where the new form applies, and chance.]]
[[sym:\alpha_s||everything about the state that stays the same: its people, its habits, its offices
\gamma_t||everything about the quarter that hits all states: news, campaigns, the season
D_{st}||1 for California from July 2011 on, otherwise 0
\delta||the effect we are looking for]]
<p>Subtract twice and see what is left. Within a state, $\alpha_s$ disappears. Between the states, $\gamma_t$ disappears. What remains is $\delta$, and the difference of the $\varepsilon$.</p>
<h2>The one assumption</h2>
<p>Without the change, California would have moved like the others. This is called <b>parallel trends</b>. It speaks about something that did not happen, so no data can prove it. But one can look whether the lines were parallel <b>before</b>.</p>
[[code:r10_2||The regression, and two changes that never took place]]
<p>If we pretend that the change came earlier, the method finds +0.61 and −0.17 points. That is smaller than −2.25, but not nothing. Remember the 0.6: this is how much the states wander apart without any reason.</p>
<h2>What you must believe</h2>
<ul><li><b>Parallel trends.</b> See above.</li><li><b>Nothing else happened</b> in California in the same summer that touches the question.</li><li><b>No spilling over.</b> The new form did not change what people do in other states.</li><li><b>The same people are asked.</b> If the form had kept people from coming to the office, the share would describe a different crowd.</li></ul>
<h2>Exercises</h2>
[[ex:A town lowers the speed limit. Accidents fall from 80 to 60. In the neighbouring towns they fall from 200 to 170. Calculate the difference in differences, in numbers and in percent.||In numbers: −20 − (−30) = +10. In percent: −25% − (−15%) = −10 points. The two disagree, because the towns differ in size. Decide before you look which trend should be parallel.]]
[[ex:Why does it not disturb the method that far more people sign up in Alaska?||The level is the same before and after. It disappears in the first subtraction.]]
[[ex:A campaign for donation runs on Californian television in the autumn of 2011. What does that do?||It hits only California and only afterwards. The method cannot separate it from the form. It would make the effect of the form look better than it is.]]''',
discover=r'''
<h2>The question</h2>
<p>How sure is −2.25 points? There are millions of signatures behind the numbers, but only <b>one</b> state that changed its form. A usual standard error would count the signatures and look far too certain.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is one observation?</b> A state. There are 27.</li><li><b>What does chance look like here?</b> Ask the states themselves. Pretend for each one in turn that it had changed its form, and calculate its “effect”. For 26 of them the truth is zero.</li><li><b>What would convince you?</b> If California stood alone at the end of the row.</li></ol>
[[code:r10_3||Twenty-seven false alarms and one real change]]
<h2>Read the result carefully</h2>
<p>California is the third from below. New Hampshire and South Carolina fell even more, without any new form. Michigan rose by 12 points, and we do not know from the file why. Of 27 states, 5 lie as far from zero as California or further. By this measure the result is well possible by chance alone.</p>
<p>Take Michigan out of the comparison and the effect shrinks to −1.77. One neighbour moved it by half a point.</p>
<p>So what do we know? That the new form <b>raised</b> the share, as hoped, is hard to believe after this. That it lowered it is the best guess and not proven by this table. The authors of the study had better data, asked people in a second experiment, and also found no increase.</p>
<h2>Try to break it</h2>
<ul><li>Compare California only with the five states that had a similar share before. Is the effect still negative?</li><li>Leave out one state after the other. Between which numbers does the effect move?</li></ul>
<h2>Limits</h2>
<ul><li>Six quarters only. Slow effects are invisible.</li><li>The file has shares, not the number of people behind them.</li><li>Signing up is not the same as a transplant that takes place.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a news item of the form “since the new rule, X has fallen by 10%”. Who had no new rule, and what did X do there?</li><li>Read how Abadie and his colleagues build a “synthetic California” out of other states. Which problem from above do they solve?</li><li>Write down your comparison group and your time window <b>before</b> you download the data.</li></ol>''',
papers=["kessler2025","abadie2010"],film=F("The question at the counter"),quiz="")

L["c6"]=dict(
lead="A computer cannot write down one tenth. It takes the nearest number it has, and is wrong by less than a hair. In Vancouver in 1983, a hair three thousand times a day took away half of a stock index.",
data=["diamonds.csv"],
understand=r'''
<h2>The index that melted</h2>
<p>In January 1982 the stock exchange in Vancouver started a new index at 1,000 points. Trade was good. The index fell all the same, week after week. In November 1983 it stood near 525. Then somebody looked into the program. After every single trade the new value was stored with three decimals, and everything behind them was <b>cut off</b>. Not rounded. Cut off. Corrected, the index stood at 1,098.892.</p>
<p>On average half of a thousandth was lost each time. That is nothing. But it was always lost in the same direction, and it happened thousands of times a day.</p>
<h2>A ruler with gaps</h2>
<p>A computer has a fixed number of digits for each number. So its numbers are like the marks on a ruler: between two marks there is nothing. What lies between is moved to the nearest mark.</p>
<p>The ruler is strange. Near zero the marks are close together, and further out they stand further apart. There are always about 16 digits. For 1 that is far finer than anything you can measure. For ten million billions the next mark is 2 away. Add 1 there, and nothing happens.</p>
[[sim:digits]]
<h2>One tenth does not exist</h2>
<p>You know this from paper: one third is 0.333 and never ends. A computer counts in twos, and there one tenth never ends. It keeps the nearest mark. That is why 0.1 + 0.2 is 0.30000000000000004.</p>
<h2>Three things people get wrong</h2>
[[mis:Computers calculate exactly.||They calculate exactly what is on their ruler. Everything else is moved to the next mark, after each step.
Such tiny errors can never matter.||One does not. A million in the same direction do, and so does the difference of two large, almost equal numbers.
More decimals in the output mean more precision.||They only show more of what is there, including the error.]]''',
master=r'''
<h2>How a number is stored</h2>
<p>A usual number takes 64 bits: one for the sign, 11 for the size and 52 for the digits.</p>
[[eq:x=\pm\,(1.b_1b_2\dots b_{52})_2\cdot2^{\,e}||A sign, 53 binary digits of which the first is always 1, and a power of two that moves the point.]]
[[eq:\text{fl}(x)=x\,(1+\delta),\qquad |\delta|\le 2^{-53}\approx1.1\cdot10^{-16}||What is stored is the true value with a tiny relative error.]]
[[sym:\text{fl}(x)||the number on the ruler that is nearest to x
\delta||the relative error of one rounding
e||the exponent. It decides how far apart the marks are]]
[[code:c6_1||The ruler, seen from inside]]
<p>So never ask whether two calculated numbers are <b>equal</b>. Ask whether they are close enough, and say what enough means.</p>
<h2>Errors that add up, and errors that cancel</h2>
<p>If you round to the nearest mark, you are sometimes too high and sometimes too low. After $n$ steps the errors have mostly cancelled, and what is left grows like $\sqrt n$. If you always cut off, it grows like $n$:</p>
[[eq:\text{round: }\approx \tfrac{u}{\sqrt{12}}\sqrt{n}\qquad\text{cut off: }\approx \tfrac{u}{2}\,n||u is the distance between two marks. For a million steps the second is about 1,700 times as large.]]
[[code:c6_2||An index like the one in Vancouver, made up again]]
<p>Our index is invented, only the size of the steps and their number are taken from the story. With 1.29 million steps, rounding costs 0.2 points. Cutting off costs 644, almost exactly half a thousandth for each step.</p>
<h2>The dangerous minus</h2>
<p>Take 1.0000001 − 1.0000000 with eight digits. Seven of them cancel, and the one that is left may be nothing but error. Whenever two large and almost equal numbers are subtracted, look for another formula. That is why one does not calculate a variance as the mean of the squares minus the square of the mean.</p>
<h2>What you must believe</h2>
<ul><li><b>Relative, not absolute.</b> 16 digits are plenty for a distance to the moon in millimetres and still not enough to add 1 to ten million billions.</li><li><b>The order matters.</b> $(a+b)+c$ and $a+(b+c)$ can differ.</li><li><b>Many programs use 32 bits</b> to be fast, above all in artificial intelligence. Those are only about 7 digits.</li></ul>
<h2>Exercises</h2>
[[ex:Why does a loop that starts at 0 and adds 0.1 until it is equal to 1 never stop?||After ten steps the sum is 0.9999999999999999, not 1. Count the steps with whole numbers instead.]]
[[ex:A machine keeps three decimal digits. Calculate 1.00 + 0.004 + 0.004 + 0.004 from the left, and then from the right.||From the left: 1.00 + 0.004 = 1.004 becomes 1.00, three times. Result 1.00. From the right: 0.012 + 1.00 = 1.012 becomes 1.01. Begin with the small ones.]]
[[ex:An account pays interest and the bank cuts off after two decimals. 5 million accounts, every month. How much is cut off in a year?||On average half a cent · 5,000,000 · 12 = 300,000 for the bank, in whole units of the currency.]]''',
discover=r'''
<h2>The question</h2>
<p>Add up the prices of 53,940 diamonds. Nothing is easier. But do it with 32-bit numbers, as many fast programs do. Does the way you add change the sum?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is the truth?</b> The prices are whole dollars. Whole numbers are added exactly.</li><li><b>Where will it start to hurt?</b> A 32-bit number has 24 binary digits. Above $2^{24}=16{,}777{,}216$ the marks are more than one dollar apart. The sum is 212 million.</li><li><b>Three ways.</b> One after the other, in blocks, and with a memory for what fell off.</li></ol>
[[code:c6_3||One sum, three answers]]
<h2>Read the result carefully</h2>
<p>One after the other, the sum is wrong by 591 dollars. That is three millionths, and nobody would notice. In blocks it is wrong by 17. With the memory that William Kahan described on a single page in 1965 it is wrong by 1, and better is impossible: near this sum the marks are 16 dollars apart.</p>
<p>The data are the same and the machine is the same. Only the order of the additions differs. If your colleague gets a different last digit, that is often the reason, and nobody has made a mistake.</p>
<h2>Try to break it</h2>
<ul><li>Sort the prices first, from small to large, then from large to small. Which order is better, one by one?</li><li>Put the whole table a hundred times behind itself. Which of the three errors grows how fast?</li></ul>
<h2>Limits</h2>
<ul><li>The result in blocks depends on the version of the program and on the processor.</li><li>For a table of this size, 64 bits solve the problem. The question returns with billions of rows.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Open a spreadsheet and type =0.1+0.2-0.3, then =(0.1+0.2-0.3). What does it show, and why might it hide something from you?</li><li>Which of your own numbers are cut off instead of rounded? Think of ages, prices and grades.</li><li>Read Goldberg’s paper up to the first theorem. What is a guard digit?</li></ol>''',
papers=["goldberg1991","kahan1965","higham1993"],film=F("Half of a thousandth"),quiz="")

L["d5"]=dict(
lead="A decision tree asks simple questions, one after the other, like a doctor at the door. Alone it is quick, clear and often wrong. Let a few dozen careless trees vote and the mistakes of one are outvoted by the others.",
data=["mails.csv"],
understand=r'''
<h2>Twenty questions</h2>
<p>You have a pile of 4,601 e-mails, and 4 in 10 are spam. You may ask one question about each. Which one? “Does the dollar sign appear?” sorts them well: with dollars 88% are spam, without only 24%.</p>
<p>Now take each of the two piles and ask again, perhaps something different in each. And again. What grows is a <b>decision tree</b>. At its ends stand small piles that are almost pure.</p>
<h2>The tree that knows too much</h2>
<p>Ask long enough and every pile is pure. But the last questions no longer learn about spam. They learn about <b>these</b> mails. Take away a tenth of the mails, and you get a tree that looks quite different.</p>
<h2>Ask many, and let them vote</h2>
<p>That is its weakness and its strength. If trees change so easily, grow many: each from a random draw of the mails, each allowed to use only a few columns at every question. All of them are a bit careless, but careless in <b>different</b> ways. Then let them vote. That is a <b>random forest</b>.</p>
[[sim:forest]]
<h2>When a crowd is wise</h2>
<p>It needs two things. Each must be right a little more often than wrong. And they must not all make the same mistake. A hundred people who copied from the same neighbour are one person.</p>
<h2>Three things people get wrong</h2>
[[mis:More trees will overfit in the end.||More votes only make the vote steadier. It is the single tree that learns by heart.
A forest is always better than one tree.||Not if one short tree is enough and somebody has to understand it.
The important columns are the causes.||They are what the forest used. Shuffle a column and see what breaks. That says nothing about what would happen if you changed the world.]]''',
master=r'''
<h2>The best question</h2>
<p>A pile with the share $p$ of spam is mixed if $p$ is near one half. The <b>Gini impurity</b> is the chance that two mails drawn from it are of different kinds:</p>
[[eq:G=2p\,(1-p)||Zero for a pure pile, one half for a perfect mixture.]]
[[eq:\min_{j,\,t}\;\frac{n_L}{n}G_L+\frac{n_R}{n}G_R||Try every column j and every threshold t. Take the question that leaves the purest two piles, weighted by their size.]]
[[code:d5_1||The first question, from scratch]]
<p>This is greedy. It takes the best question now and never thinks about the next one. Finding the best tree of all is too expensive, so nobody does.</p>
<h2>Why voting helps</h2>
<p>Let $B$ trees have the same variance $\sigma^2$ and let any two of them be correlated with $\rho$. The variance of their mean is</p>
[[eq:\rho\,\sigma^2+\frac{1-\rho}{B}\,\sigma^2||The second part melts away with more trees. The first part stays.]]
<p>So a thousand trees that resemble each other are little better than ten. That is why each one gets different mails and at each question only a few columns. Both make $\rho$ smaller, at the price of slightly worse trees.</p>
[[code:d5_2||One careful tree against many careless ones]]
<p>The careful tree is wrong on 5.5% of the mails it knows and on 14.9% of new ones. A careless tree is worse, 15.6%. But 60 of them together are wrong on 13.3%. The gain is real and not a miracle. After ten trees there is hardly anything left to gain.</p>
<h2>The other way: boosting</h2>
<p>A forest grows its trees side by side. <b>Boosting</b> grows small trees one after the other, and each new one is trained on what the others still get wrong. That often predicts a little better, and it can overfit, so one has to know when to stop.</p>
<h2>What you must believe</h2>
<ul><li><b>Tomorrow’s mails resemble today’s.</b> Spam changes on purpose, because somebody reads such lessons too.</li><li><b>No extrapolation.</b> A tree can only answer with means of what it has seen. Beyond the edge of the data it says the same for ever.</li><li><b>Test mails must be new.</b> See below.</li></ul>
<h2>Exercises</h2>
[[ex:A pile has 10 mails, 5 of them spam. A question divides it into 4 with 4 spam and 6 with 1 spam. How far does the impurity fall?||Before: 2·0.5·0.5 = 0.5. After: 0.4·0 + 0.6·2·(1/6)(5/6) = 0.167. It falls by 0.333.]]
[[ex:Trees have the variance 1 and the correlation 0.4. What is the variance of the mean of 10 and of 1,000 trees?||0.4 + 0.6/10 = 0.46, and 0.4 + 0.6/1000 = 0.4006. The last 990 trees bring almost nothing.]]
[[ex:Three advisers are right 70% of the time, independently. How often is the majority right?||All three: 0.343. Exactly two: 3·0.49·0.3 = 0.441. Together 78.4%.]]''',
discover=r'''
<h2>The question</h2>
<p>Our forest is wrong on about 13% of new mails. Which columns does it live on? And is the test fair?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Importance by damage.</b> Shuffle one column of the test mails. If the forest gets worse, it needed the column.</li><li><b>Look for twins.</b> The same newsletter is sent a thousand times. If a mail is in the training part and its twin in the test part, then the forest has seen the answer.</li></ol>
[[code:d5_3||What the forest needs, and what it has seen before]]
<h2>Read the result carefully</h2>
<p>Exclamation marks matter most. Without them the error doubles. The word “make” is almost useless here, although it is one of the six columns.</p>
<p>The second part is more important. 39% of the test mails have a twin in the training part with exactly the same six numbers. On those the forest is wrong in 8.7% of cases, on the others in 15.9%. The honest number for a <b>really</b> new mail is closer to 16% than to 13%.</p>
<p>Careful also here: many twins are short mails in which all six numbers are almost zero. They need not be the same letter. The table cannot tell us.</p>
<h2>Try to break it</h2>
<ul><li>Remove all duplicates first, then divide into two parts. How much worse are the tree and the forest?</li><li>Let every question use all six columns instead of two. Do more trees still help?</li></ul>
<h2>Limits</h2>
<ul><li>The mails are from the late 1990s and from one company. Its own name was a sign of good mail.</li><li>Six of 57 columns. With all of them the error is much smaller.</li><li>An error is not always equal. A lost letter from a friend is worse than a piece of spam.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take any table with a known split into training and test. Count the twins.</li><li>Write down the three questions that you ask before you buy something. Is the order the best one?</li><li>Read why trees still beat neural networks on many tables. Which of the three reasons applies to your data?</li></ol>''',
papers=["breiman2001","grinsztajn2022"],film=F("Careless in different ways"),quiz="")

L["a4"]=dict(
lead="A machine has never tasted bread. But it can count which words stand beside it. Do that for every word in eighteen old books, and bread moves in next to wine, meat and corn, and the bank lies beside a hill.",
data=["words.csv"],
understand=r'''
<h2>You know a word by its company</h2>
<p>“After the meal she poured a glass of dark, sweet <i>tesgüino</i>.” You have probably never seen the word, and you know a good deal already: one can drink it. You did not look it up. Its neighbours told you.</p>
<p>A machine can use the same trick. It reads a lot and keeps a tally: which words stood within four places of <i>bread</i>? <i>Eat</i> 104 times, <i>drink</i> 19 times, <i>lord</i> 9 times. Each word becomes a row of numbers. Words that live in similar company get similar rows.</p>
<h2>A row of numbers is a place</h2>
<p>Two numbers are a point on a map, three a point in a room. Six hundred are a point in a space nobody can imagine, but distances work there as well. Such a place for a word is called an <b>embedding</b>. Near means: used in the same way.</p>
[[sim:words]]
<h2>Where does the bank live?</h2>
<p>That depends on what you read. In our eighteen books, from the Bible to <i>Alice in Wonderland</i>, the nearest words to <i>bank</i> are <i>hill</i> and <i>mountain</i>. It is the bank of a river. A machine that read today’s newspapers would put it beside <i>money</i>. A machine learns the world of its books, with everything that was taken for granted in them.</p>
<h2>Three things people get wrong</h2>
[[mis:The machine knows what bread is.||It knows how the word is used. That is a lot, and it is not the taste.
Near means the same.||<i>Happy</i> and <i>sorry</i> are close, because both follow “I am”. Opposites often live next door to each other.
One place for each word is enough.||A bank has two addresses. One arrow for both ends up somewhere in between. This is why attention was invented.]]''',
master=r'''
<h2>Counting is not enough</h2>
[[code:a4_1||Rows of counts]]
<p>By counts alone almost everything is close to everything, above 0.9. The reason is in the first two columns: <i>the</i> and <i>and</i> stand beside every word and drown out the rest. Bread is as near to gold as to wine.</p>
<h2>How surprising is the company?</h2>
<p>So do not ask how often two words meet. Ask how much more often than they would by chance:</p>
[[eq:\text{PPMI}(w,c)=\max\!\Big(0,\;\ln\frac{P(w,c)}{P(w)\,P(c)}\Big)||The logarithm of how many times more often than by chance the two stand together. Below chance counts as zero.]]
[[sym:P(w,c)||the share of all pairs that are this word with this neighbour
P(w)P(c)||the share one would expect if neighbours were drawn blindly]]
<p><i>The</i> is everywhere, so it surprises nobody and gets a value near zero.</p>
<h2>Six hundred numbers are too many</h2>
<p>Many columns say almost the same: <i>eat</i>, <i>ate</i>, <i>drink</i>. The singular value decomposition from the first school finds a few directions that carry most of it. We keep 20.</p>
[[code:a4_2||Surprise, then twenty directions]]
<p>Closeness is measured by the angle between two arrows, so that a frequent word does not win by its length:</p>
[[eq:\cos(a,b)=\frac{a\cdot b}{\lVert a\rVert\,\lVert b\rVert}||1 for the same direction, 0 for a right angle.]]
<h2>And the famous methods?</h2>
<p>Programs such as word2vec learn the arrows step by step: guess the neighbour, be corrected, move a little. In 2015 Levy, Goldberg and Dagan compared them with counting, and found that much of the difference came from settings that one can use in both. Inside a language model it is the same: the first thing it does with your text is to look up an arrow for each piece of a word.</p>
<h2>Before the arrow: pieces. After it: order</h2>
<p>Which words get a row at all? A language has endless new ones, so modern systems cut the text into <b>tokens</b>, frequent pieces such as “un”, “believ” and “able”. A rare word is then a short chain of known pieces, and nothing is ever missing from the list.</p>
<p>And a sentence is more than a bag of arrows. “Dog bites man” and “man bites dog” hold the same three. A <b>recurrent neural network</b> reads one arrow after the other and carries a memory along. It worked, but the memory of the beginning faded in long sentences, and that is the problem the lesson about attention begins with.</p>
<h2>What you must believe</h2>
<ul><li><b>Company tells the meaning.</b> For things nobody mentions because they are obvious, it does not. Hardly any book says that sheep breathe.</li><li><b>The books are a fair sample.</b> Ours are old, English, and mostly by men.</li><li><b>One arrow for each word.</b> See the bank.</li></ul>
<h2>Exercises</h2>
[[ex:In 1,000,000 pairs, “salt” appears 1,000 times, “pepper” 500 times, and both together 40 times. How surprising is that?||By chance: 1,000 · 500 / 1,000,000 = 0.5. So 80 times as often, and ln 80 = 4.4.]]
[[ex:a = (3, 4) and b = (4, 3). Calculate the cosine.||(12 + 12) / (5 · 5) = 0.96.]]
[[ex:Why do “hot” and “cold” get similar arrows?||They stand in the same places: the water is hot, the water is cold, a hot day, a cold day. The method sees the use, not the sense.]]''',
discover=r'''
<h2>The question</h2>
<p>How do you find out whether such arrows are any good? Nice examples prove nothing, because somebody chose them. We need a test with a number. And how many directions should one keep?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The test.</b> 94 of our words belong to twelve groups that we wrote down before: family, food, colours, animals and so on. For each word we look at its nearest neighbour. Is it from the same group?</li><li><b>Compare with luck.</b> A blind guess hits the group in 8% of cases.</li><li><b>Expect a valley the other way round.</b> With 2 directions everything is squeezed, with all 600 the grain comes back.</li></ol>
[[code:a4_3||A test for arrows, and the address of the bank]]
<h2>Read the result carefully</h2>
<p>Raw counts put the nearest neighbour into the right group in 63% of cases, surprise in 76%. With ten directions it is 86%. With fifty it falls again to 71%. As with the noisy picture in the lesson about the SVD, throwing away makes it better.</p>
<p>The bank is closer to river, hill and shore (0.44) than to money, gold and silver (0.33). The difference is not large, and the word is not frequent. It fits what we know about the books, and it is no proof.</p>
<h2>Try to break it</h2>
<ul><li>We looked at five numbers of directions and named the best. That is a search. How would you check it with new words?</li><li>Which words are in the wrong company? Print the misses for ten directions. Are they mistakes, or is our list too strict?</li></ul>
<h2>Limits</h2>
<ul><li>2.1 million words are little. Large models read a million times as much.</li><li>We chose the 102 words ourselves, and mostly concrete ones. “Justice” would be harder.</li><li>Arrows also learn prejudices. In 2017 Caliskan and her colleagues found in them the same associations between names, jobs and sexes that tests find in people.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take the word for your own job. Which ten words stand beside it in the news? Which are missing?</li><li>Collect twenty words that have changed their meaning in the last hundred years. How could one see it in the arrows?</li><li>Go on to the lesson about attention, and see how a sentence moves the arrow of a word.</li></ol>''',
papers=["levy2015","caliskan2017"],film=F("The company of words"),quiz="")

L["e7"]=dict(
lead="The names were removed, so the data were safe. That was believed for a long time. But you are the only person of your age, your sex and your place. Privacy does not need secrets. It needs a coin.",
data=["census.csv"],
understand=r'''
<h2>No names, and still found</h2>
<p>A hospital gives its records to researchers. It is careful and removes all names. What is left is harmless: date of birth, sex, postal code, diagnosis. In the 1990s Latanya Sweeney, then a student, bought the public list of voters of one city for twenty dollars. It held names, dates of birth, sex and postal codes. She laid the two lists side by side.</p>
<p>In that city only one person had the same date of birth, sex and postal code as the governor of the state. And with that his medical record had a name. Critics later pointed out that the list held only a part of the people who live there, and that he was easy to recognise because he was famous. The weakness is real all the same.</p>
<h2>You are rarer than you think</h2>
<p>Many people are 35. Many live in your street. Many have your sex. But each new fact divides the crowd in which you hide, and after a few of them you stand alone.</p>
<h2>The coin that protects</h2>
<p>How do you ask people something they do not want to admit? In 1965 Stanley Warner had an idea. Before you answer, toss a coin where nobody can see it. <b>Heads:</b> tell the truth. <b>Tails:</b> toss again and say “yes” for heads and “no” for tails, whatever is true.</p>
<p>Now your “yes” proves nothing. It may have been the coin. But among a thousand answers one knows how many the coin has made, and can subtract them.</p>
[[sim:coin]]
<h2>Three things people get wrong</h2>
[[mis:Without names, data are anonymous.||A few ordinary facts together are a name. The question is what other lists exist, and nobody knows them all.
I have nothing to hide.||The list of the others also becomes useful with you in it. And what is harmless today is decided by somebody else tomorrow.
Noise makes data useless.||It hides one and hardly disturbs a thousand. That is the whole trick.]]''',
master=r'''
<h2>Counting the lonely</h2>
<p>A table is <b>k-anonymous</b> if every combination of facts that others may know appears at least $k$ times. How far are ordinary data from that?</p>
[[code:e7_1||Five hundred people from a census]]
<p>State, age and sex are enough to make 82% of these 500 people the only one of their kind. This is a small sample. In the whole country many others share the three facts. But whoever knows that you are in the sample has found you.</p>
<h2>Coarser answers</h2>
[[code:e7_2||Bigger drawers]]
<p>Decades instead of ages and two regions instead of states bring the share down from 82% to almost nothing. The price is that many questions can no longer be asked. And a crowd is not enough: if all members of your crowd have the same illness, one does not need to know which of them you are.</p>
<h2>A promise that can be proved</h2>
<p>Whoever hides behind a crowd has to know what others know. <b>Differential privacy</b> turns the question round. It does not promise that nobody finds out anything about you. It promises that it makes almost no difference whether you are in the data:</p>
[[eq:\frac{P(\text{answer}\mid\text{with you})}{P(\text{answer}\mid\text{without you})}\le e^{\varepsilon}||Whatever is published, it is at most e to the epsilon times as likely as it would have been without you.]]
[[sym:\varepsilon||the budget. 0 means perfect protection and no information, 0.1 is strict, 5 is hardly a protection
e^\varepsilon||how strongly one answer may change the odds about you]]
<p>The coin keeps this promise. With the rule from above, a person for whom the answer is yes says yes in 75% of cases, and one for whom it is no in 25%. The ratio is 3, so $\varepsilon=\ln3\approx1.1$. The true share comes back like this:</p>
[[eq:\hat\pi=\frac{\hat y-\tfrac14}{\tfrac12}||Subtract the quarter that the coin made, and double the rest.]]
<h2>Privacy is one of four promises</h2>
[[table:Four promises about data, and who notices when they are broken||Promise|Question|A check that a machine can do every day||Quality|Is it right?|Count rows, empty cells and impossible values, and compare with yesterday||Governance|Who decides, and what does the column mean?|Every table has an owner, a description and a date on which it is deleted||Security|Who can get in?|Each person sees only what the work needs, and every look is written down||Privacy|What does it say about one person?|Smallest crowd, and the budget that has been spent]]
<p>The first three keep the wrong people and the wrong numbers out. The fourth is about the people who are <b>allowed</b> in, and about everything that is published.</p>
<h2>What you must believe</h2>
<ul><li><b>The coin is really tossed.</b> If the program quietly keeps the true answer, everything is lost.</li><li><b>The budget is counted.</b> Each new answer costs. See below what happens if one may ask for ever.</li></ul>
<h2>Exercises</h2>
[[ex:Of 1,000 people, 400 say yes, with the rule above. How many are it really?||(0.4 − 0.25) / 0.5 = 0.30. About 300.]]
[[ex:The true share is 30%. Somebody says yes. How likely is it that it is true?||0.3 · 0.75 / (0.3 · 0.75 + 0.7 · 0.25) = 0.225 / 0.4 = 56%. Before it was 30%.]]
[[ex:A company publishes the mean salary of a department each month. In May one person leaves. What can everybody calculate?||Mean times number before, minus mean times number after: the salary of the person who left.]]''',
discover=r'''
<h2>The question</h2>
<p>Suppose only totals are published and never a row. Is that enough? And how much noise is needed?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Be the attacker.</b> Whoever wants to protect data has to try to break in first.</li><li><b>Two numbers.</b> How well can one guess about one person, and how wrong is the published total?</li></ol>
[[code:e7_3||Two harmless questions, one stolen secret]]
<h2>Read the result carefully</h2>
<p>192 married people with the first person, 191 without. Two totals, and everybody knows that person 1 is married. No row was ever shown.</p>
<p>With noise and epsilon 0.5, whoever guesses is right in 56% of cases. That is little more than tossing a coin. The total is wrong by about 2 of 192, which disturbs nobody. That is a good bargain.</p>
<p>But ask the same question a thousand times and take the mean, and the noise is gone: 0.92, so almost certainly 1. Noise protects only if somebody counts the questions and stops. This limit is the real invention, and the most unpopular part of it.</p>
<h2>Try to break it</h2>
<ul><li>Give the same noisy answer every time the same question is asked. Does that repair it? Ask the question a little differently.</li><li>With how many questions does the guess reach 90% at epsilon 0.5?</li></ul>
<h2>Limits</h2>
<ul><li>Small groups suffer. In a village with 12 people an error of 2 is large, and the noise is the same.</li><li>Whether epsilon should be 0.1 or 5 is no question of mathematics. Somebody has to decide it, and should say it aloud.</li><li>This protects against learning something from the published numbers. It does not help against a stolen laptop.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down five harmless facts about yourself. After which one are you alone in your town?</li><li>Which table in your organisation is called “anonymous”? Which second list would undo that? Do not try it on real people. Describe it, and tell the person responsible.</li><li>Ask twenty friends an awkward question with the coin. Is the result believable? Calculate how large the error is with twenty people.</li></ol>
<p>Finding out who is behind a record without permission harms people and is against the law in many countries. The code here uses a published sample without names.</p>''',
papers=["sweeney2002","warner1965","dwork2006"],film=F("The only one"),quiz="")

L["p1"]=dict(
lead="The Earth has become warmer by about one degree. But the Sun changes too, and volcanoes, and the climate changed long before us. So how can one know who did it? In the same way as in any other case: by asking what each suspect would have left behind.",
data=["climate.csv"],
understand=r'''
<h2>A blanket at night</h2>
<p>You lie in bed and are cold. You take a second blanket. The blanket does not heat. It only lets less warmth out, and you become warmer until just as much goes out as you produce. Then it stops.</p>
<p>The Earth receives light from the Sun and sends warmth into space. Carbon dioxide and some other gases let the light in and hold back a part of the warmth. More of them is a thicker blanket. This has been known since the 19th century, long before anybody could measure that it was getting warmer.</p>
<h2>The suspects</h2>
<ul><li><b>The Sun.</b> Its strength goes up and down a little, in a rhythm of about eleven years.</li><li><b>Volcanoes.</b> Large eruptions throw dust high into the air. It shades the Earth and falls out after a few years.</li><li><b>Gases.</b> They stay for a long time, and there are more every year.</li><li><b>Particles</b> from chimneys and exhausts. They shade as well, and hide a part of the warming.</li></ul>
<p>Each of them pushes on the warmth of the Earth. How hard is measured in watts for each square metre. So one can build a small model of the Earth and let the suspects push, one at a time and together.</p>
[[sim:earth]]
<h2>The fingerprint</h2>
<p>There is a second piece of evidence. If the Sun were the reason, the whole air would become warmer, from the ground up to the highest layers. If a thicker blanket is the reason, it becomes warmer below it and <b>colder above it</b>. That is what satellites and balloons have measured since they exist: warmer below, colder in the stratosphere.</p>
<h2>Where the gases come from</h2>
<p>Mostly from burning coal, oil and gas, for electricity, heat, transport and industry. A smaller part comes from forests that are cut down and from farming. Because carbon dioxide stays in the air for centuries, what counts is the sum of all years, not only this one. A smaller stream into a full bath still raises the water.</p>
<h2>Three things people get wrong</h2>
[[mis:The climate has always changed, so it is natural this time too.||There have always been forest fires. That does not mean that nobody ever lights one. The question is what changed this time.
A cold winter disproves it.||One winter in one place is weather. The mean of the whole Earth over ten years is what the question is about.
Correlation: both curves simply go up.||That alone would be weak, indeed. The case rests on physics known before, on the size of the push, on the shape in height and on tests like the volcano below.]]''',
master=r'''
<h2>The Earth in one equation</h2>
<p>Let $T$ be how much warmer the Earth is than before. A push $F$ warms it. A warmer Earth sends out more, $\lambda T$. What is left over goes into the sea and warms it:</p>
[[eq:C\,\frac{dT}{dt}=F(t)-\lambda\,T||The sea stores what comes in minus what goes out.]]
[[sym:F||the push, called radiative forcing, in watts for each square metre
\lambda||the feedback: how much more the Earth sends out for each degree. A small value means a sensitive climate
C||the warmed layer of the sea, which makes everything slow]]
<p>If the push stays the same, the warming ends where both sides are equal: $T=F/\lambda$. With $\lambda=1.3$ and one watt that is 0.77 degrees, and after ten years most of it has been reached.</p>
[[code:p1_1||The measurements and the pushes]]
<p>Between the 1880s and the years 2010 to 2019, people pushed with 2.23 watts. The Sun changed by 0.03. The 0.38 for the volcanoes comes from the beginning: Krakatoa erupted in 1883, and the 1880s were darkened by it.</p>
<h2>Which world looks like ours?</h2>
<p>We give each world its best chance: the feedback $\lambda$ may be chosen freely so that it fits as well as possible.</p>
[[code:p1_2||Three worlds, each at its best]]
<p>With nature alone the fit needs a climate that is extremely sensitive, and still reaches only 0.40 of 1.06 degrees. With people, or with both, the curve follows the measurements to about 0.14 degrees. That is roughly how much single years jump up and down anyway.</p>
<h2>What you must believe</h2>
<ul><li><b>The pushes are roughly right.</b> For gases they are well known, for particles much less.</li><li><b>One number for the whole Earth.</b> Real models calculate air, sea and ice in thousands of boxes. This one is for understanding.</li><li><b>The shallow sea is enough</b> for a hundred years. The deep sea makes the late part slower still.</li></ul>
<h2>Exercises</h2>
[[ex:The push is 3 watts and λ is 1.5. How warm does it become in the end?||3 / 1.5 = 2 degrees.]]
[[ex:Why does it go on warming for a while if the push stops growing?||The sea is still catching up. T is below F/λ, so more comes in than goes out until the two are equal.]]
[[ex:Particles from chimneys cool. Suppose all of them disappeared in one year. What would happen?||The push would rise by about one watt, and with it the temperature. The particles have hidden a part of the warming.]]''',
discover=r'''
<h2>The question</h2>
<p>A curve that was fitted to the data also fits the data. That is no great art. The hard question is: could the model have <b>known</b> what came later? We hide everything after 1970.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>One number is learned,</b> the feedback, from 1880 to 1970 only.</li><li><b>Then the model runs to 2019.</b> It gets the pushes, and no temperature.</li><li><b>A second test that nobody planned.</b> In June 1991 the volcano Pinatubo erupted. If the model is any good, it must cool at the right time and by the right amount.</li><li><b>What would refute it?</b> A miss of half a degree, or no dip.</li></ol>
[[code:p1_3||A forecast that did not know the end]]
<h2>Read the result carefully</h2>
<p>With the years until 1970 the model predicts 1.12 degrees for 2010 to 2019. 1.06 were measured. For Pinatubo it gives −0.21 degrees and −0.20 were measured. The volcano is a test in the open air, and it was passed by a single line of physics.</p>
<p>Then the suspects are taken out one by one. Without the Sun’s changes almost nothing is different. Without carbon dioxide only 0.33 degrees remain. Without the particles it would be 1.63: they have hidden a third.</p>
<p>Be fair to the doubt: the pushes were put together by people who knew the temperatures, and the push of the particles is uncertain. If it were quite different, λ would be different too. What would not change is the place of the Sun in this list. Its push is measured by satellites and has not grown.</p>
<h2>Try to break it</h2>
<ul><li>Set SEA to 4 and to 20. Which results change, and which do not?</li><li>Halve the particles. What happens to the feedback, and to the forecast?</li><li>Learn from 1880 to 1940 only. Does it still work? What does that say about the method?</li></ul>
<h2>Limits</h2>
<ul><li>No El Niño, no currents, no regions. The jumps from year to year are missing.</li><li>The model says nothing about what should be done. That depends on what people value, and on costs and risks.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Get the temperatures of the city you live in. How many years do you need before the trend is visible above the weather?</li><li>Hansen and his colleagues published a forecast for Pinatubo in January 1992. Compare it with what came.</li><li>Take another claim about causes that divides people. Which fingerprint would each side expect? Write it down before you look.</li></ol>''',
papers=["santer2013","hansen1992"],film=F("Who warmed the Earth?"),quiz="")

L["t4"]=dict(
lead="In 1846 a planet was found at a desk, because Newton was right. In 1859 the same man, with the same method, found another one. It had a name and an orbit, and it did not exist. When should one give up a theory?",
data=[],
understand=r'''
<h2>A triumph</h2>
<p>In the 1840s Uranus did not keep to its path. Either Newton’s law was wrong or something was pulling. Urbain Le Verrier calculated where the something had to be. In September 1846 an astronomer in Berlin pointed his telescope there and found Neptune on the same night.</p>
<h2>And then again</h2>
<p>In 1859 Le Verrier had a new problem. The orbit of Mercury turns slowly, and a tiny part of it, 38 seconds of arc in a century by his count, could not be explained by the other planets. He knew what to do. There had to be a planet close to the Sun. It was called <b>Vulcan</b>. A country doctor wrote that he had seen it. For decades people looked for it, at sunrise, at sunset, during eclipses. Some saw something. It never was in the same place twice.</p>
<h2>Same method, other end</h2>
<p>Was it foolish to look for Vulcan? No. The same thought had found Neptune. Nobody drops a theory because of one odd number, and nobody should. First one looks for an error, then for something hidden, then for a small repair.</p>
<p>But repairs have a price. A theory that may add a planet wherever something does not fit can explain everything. And what fits everything says nothing.</p>
[[sim:theory]]
<h2>What decided it</h2>
<p>In November 1915 Einstein calculated the orbit of Mercury with his new law of gravity. The law had not been made for Mercury, and it had no screw one could turn. Out came 43 seconds of arc in a century, the missing part. He later wrote that he had been beside himself with joy for days.</p>
<h2>Three things people get wrong</h2>
[[mis:One contrary fact refutes a theory.||Usually it first refutes something smaller: a measurement, an assumption on the side, a missing planet.
A theory that explains everything is strong.||A strong theory forbids something. Ask what must not happen.
In the end Newton was simply wrong.||His law still flies our space probes. It is the special case for weak gravity, and now one knows where it ends.]]''',
master=r'''
<h2>What the new law says</h2>
<p>By Einstein’s law every orbit turns a little with each trip around the Sun:</p>
[[eq:\Delta\varphi=\frac{6\pi\,GM}{c^2\,a\,(1-e^2)}||The closer to the Sun and the longer the ellipse, the more the orbit turns.]]
[[sym:GM||the strength of the Sun’s pull, known from the length of our year
c||the speed of light
a,\;e||how large the orbit is, and how far from a circle]]
[[code:t4_1||A number that nobody could adjust]]
<h2>A rival with a screw</h2>
<p>In 1894, long before Einstein, Asaph Hall had another idea. Perhaps gravity does not fall with the distance to the power of 2, but of 2.00000016. Then every orbit turns by itself, and with this value Mercury is saved. One number was observed and one number was chosen. Of course it fits.</p>
<p>So look where the theory had no chance to adapt itself: at the other planets.</p>
[[code:t4_2||The price of a repair]]
<p>For Venus Hall’s law gives 16.83 and 8.62 were measured. For the Earth it gives 10.35, and 3.84 were measured. Saved in one place, sunk in two. Einstein’s law gives all three, with nothing to adjust.</p>
<h2>How to compare theories</h2>
<p>A theory with free numbers spreads its bets. If it can live with many outcomes, it can say little for each:</p>
[[eq:\frac{P(\text{A}\mid y)}{P(\text{B}\mid y)}=\frac{P(\text{A})}{P(\text{B})}\cdot\frac{P(y\mid\text{A})}{P(y\mid\text{B})}||What you think afterwards is what you thought before, times how much better A predicted the data than B.]]
<p>Karl Popper put it more strictly: a theory earns trust by surviving tests in which it could have <b>failed</b>. Thomas Kuhn looked at history and saw something less tidy: as long as there is nothing better, people live with the odd numbers. Both describe Mercury well. For 56 years everybody knew the problem, and hardly anybody left Newton, because there was nowhere to go.</p>
<h2>What you must believe</h2>
<ul><li><b>The measurement is right.</b> The 43 seconds are what is left after subtracting the pull of all the planets, more than ten times as much.</li><li><b>The alternatives are on the table.</b> One can only compare what somebody has thought of.</li></ul>
<h2>Exercises</h2>
[[ex:Theory A says: the result is between 40 and 45. Theory B says: between 0 and 1,000. 43 is measured. By which factor does A gain, if both spread their bets evenly?||A gave each value 1/5, B gave it 1/1,000. A gains by the factor 200.]]
[[ex:“This diet works for everyone who really follows it.” What does this sentence forbid?||Nothing. Whoever fails has not really followed it. Ask before how one would notice that somebody followed it.]]
[[ex:Mercury makes 415 trips in a century. By how much does its orbit turn with each of them, by Einstein?||42.98 / 415 = 0.104 seconds of arc. That is a small coin seen from about 40 kilometres away.]]''',
discover=r'''
<h2>The question</h2>
<p>Mercury was known before. A new theory should also predict something nobody has seen. Einstein’s law says that light bends near the Sun, by 1.75 seconds of arc at its edge. With Newton one gets half of it, 0.87. In May 1919 two British expeditions photographed the stars beside the darkened Sun, in Sobral in Brazil and on the island of Principe. Was the case really closed by that?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Three theories on the table:</b> no bending, half, full.</li><li><b>Three instruments.</b> A small telescope in Sobral, a larger one there whose pictures were out of focus, and one in Principe that saw few stars through clouds.</li><li><b>The awkward one is in the table as well.</b> Its result depended on how one read the plates: 0.93 or 1.52.</li></ol>
[[code:t4_3||An eclipse on the scales]]
<h2>Read the result carefully</h2>
<p>The small telescope measured 1.98 with an error of 0.18. That is 6.2 errors away from Newton and 1.3 from Einstein. It decides almost alone. The factor of 300 million sounds overwhelming. It holds only if the error is really 0.18, and if nothing else was wrong. Nobody should believe such factors to the last digit.</p>
<p>Principe alone helps Einstein by a factor of about 4. That is little. And the third instrument, read in one way, speaks for Newton by a factor of about 5. Read in the other way it speaks for Einstein by 2.5. The authors put it aside, gave their reasons and printed the numbers. Historians still discuss it. Later eclipses and radio telescopes have confirmed the full value to better than one part in a thousand.</p>
<h2>Try to break it</h2>
<ul><li>Double all errors. How large is the factor now?</li><li>Suppose you had been against Einstein in 1919. Which argument would have been fair, and which one an excuse?</li></ul>
<h2>Limits</h2>
<ul><li>The error of 0.45 for the third instrument is our assumption. The report gives none.</li><li>We compare three numbers, not three whole theories.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down a belief that matters to you. What would you have to see to give it up? If you find nothing, what does that say?</li><li>Take a theory from your field and list its repairs of the last twenty years. Did they predict something new, or did they only save something old?</li><li>Read Platt’s article of 1964. Which of his steps does your own last project lack?</li></ol>''',
papers=["dyson1920","will2014","platt1964"],film=F("The planet that was not there"),quiz="")
