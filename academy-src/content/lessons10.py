"""The remaining lessons, seventh part: likelihood, potential outcomes, testing programs, choosing models, backpropagation. Same form as lessons9.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts9.py
L["s6"]=dict(
lead="Something has happened. Many worlds could have brought it about. Maximum likelihood chooses the one in which it is the least surprising.",
data=["remission.csv"],
understand=r'''
<h2>How many fish are in the lake?</h2>
<p>You cannot count them. They swim about, and most of them you never see. But you have a net, a boat and two days.</p>
<p>On the first day you catch 100 fish, give each one a small mark, and let them go. A week later you catch 80. Eight of them carry your mark.</p>
<p>Now you do not ask how many fish there are. You ask: <b>in which lake would such a catch be least surprising?</b> If only 300 fish lived in it, every third one would be marked, and 8 of 80 would be next to impossible. If there were 4,000, two marks would be normal, and not eight. With 1,000 fish every tenth is marked, and 8 of 80 is just what one would expect.</p>
<p>So the best answer is 1,000. It is not certain. It is the lake that explains the catch best.</p>
[[sim:lake]]
<h2>One hill, two answers</h2>
<p>Draw for each lake how well it explains the catch, and you get a hill. The <b>top</b> is your answer. Its <b>width</b> says how sure you may be. Here the lakes from about 600 to 2,100 explain the catch nearly as well. Eight marks are not many.</p>
<h2>Three things people get wrong</h2>
[[mis:The likelihood says how probable each lake is.||It says how probable the catch is, in each lake. For the other direction one needs to know how common such lakes are.
The most likely value is the true one.||It is the one that fits best. With few data it can lie far off.
A better fit is always better.||A world made to measure for the data fits everything, and explains nothing.]]''',
master=r'''
<h2>Turn the question round</h2>
<p>A probability starts from a known world and asks about data. The <b>likelihood</b> is the same number, read the other way round: the data are fixed, and the world varies.</p>
[[eq:L(\theta)=P(\text{data}\mid\theta),\qquad \hat\theta=\arg\max_\theta L(\theta)||L of theta: how probable the data are if the world is theta. The hat marks the world for which this is largest.]]
[[code:s6_1||The lake]]
<p>Many independent facts multiply, and the product soon becomes tiny. So one takes the logarithm, which turns products into sums and leaves the top where it was.</p>
[[eq:\ell(\theta)=\sum_i\ln p(x_i\mid\theta)||The log-likelihood: each fact adds its own part.]]
<p>All worlds whose log-likelihood lies less than 1.92 below the top form a range that holds the truth in about 95 of 100 cases, if there are enough data.</p>
<h2>Where the mean fails</h2>
<p>A lighthouse stands off a straight coast and turns. Its flashes hit the shore at random places. Where on the coast is it? One would take the mean of the hits.</p>
[[code:s6_2||The lighthouse]]
<p>The mean never settles, even after 5,000 flashes. Some flashes leave almost parallel to the shore and land very far away, and each of them pulls the mean along. The likelihood knows how such hits come about. After 100 flashes it is off by 50 metres, after 5,000 by 30. The mean is then off by 44 kilometres.</p>
<h2>What you must believe</h2>
<ul><li><b>The kind of world is right.</b> The method finds the best lake among those you allow. If fish with a mark avoid the net, none of them is right.</li><li><b>The facts are independent,</b> or you have written down how they are connected.</li><li><b>There are enough of them.</b> With few, the answer can also be off to one side on average.</li></ul>
<h2>Exercises</h2>
[[ex:You mark 60 birds and later catch 50, of which 6 have a mark. What is the most likely number of birds?||60 · 50 / 6 = 500.]]
[[ex:A coin shows heads 7 times in 10. Which chance of heads makes this most probable?||0.7. The likelihood is p⁷(1 − p)³, and its slope is zero there.]]
[[ex:How much better does p = 0.7 explain the 7 heads than a fair coin?||0.7⁷ · 0.3³ / 0.5¹⁰ = 2.3 times. Hardly worth mentioning.]]''',
discover=r'''
<h2>The question</h2>
<p>In 1963, 42 patients whose leukaemia had gone back received either a drug called 6-MP or a placebo. How many weeks did they stay well? With the drug, 12 of the 21 were still well when they were last seen. Nobody knows their number of weeks. One only knows: at least so many.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The world:</b> in every week the illness comes back with the same chance, one for each group.</li><li><b>Those still well:</b> their fact is “nothing for t weeks”, and this has a probability, too. So they can stay in.</li><li><b>Guess:</b> how wrong would the rate be if one left them out?</li></ol>
[[code:s6_3||At least so many weeks]]
<h2>Read the result carefully</h2>
<p>The most likely rate is simply the number of relapses divided by all weeks that were observed: 9 in 359 weeks with the drug, 21 in 182 weeks without. The drug makes a relapse between four and five times rarer.</p>
<p>And whoever leaves out the twelve who were still well makes the rate <b>more than three times too high</b>, 0.083 instead of 0.025. He throws away just those whom the drug has helped most. This is the strength of the likelihood: it can use half a fact.</p>
<h2>Try to break it</h2>
<ul><li>Is one rate for all weeks right? Calculate it for the first ten weeks and for the later ones.</li><li>Move the last date: call everybody still well who lasted longer than 15 weeks. How much does the rate change?</li></ul>
<h2>Limits</h2>
<ul><li>Those still well must have dropped out for reasons that have nothing to do with their illness. The file does not say why they were no longer seen.</li><li>The patients came in pairs. We have ignored that.</li><li>This is a lesson about a method, not advice about a treatment. Leukaemia is treated differently today.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Count something that you cannot count: beans in a jar. Mark some, shake, draw. How wide is your range?</li><li>Wait at a bus stop without a timetable and write down the gaps. Which rate makes them most probable?</li><li>Where in your subject does somebody take a mean although one single value can be enormous?</li></ol>''',
papers=["fisher1922","aldrich1997","freireich1963"],film=F("How many fish are in the lake?"),quiz="")

L["r6"]=dict(
lead="You took the tablet, and the headache went away. Would it have gone anyway? Every question about causes is a question about something that did not happen.",
data=["jobs.csv"],
understand=r'''
<h2>The other track</h2>
<p>A train comes to a set of points at night. They stand to the left, and it goes left. Where would it be now if they had stood to the right? You may think about it as long as you like. There is only one train.</p>
<p>It is the same with every decision. You took the course, and today you earn more. For each person there are <b>two results</b>: one with the course, and one without. The effect of the course is the difference between the two. And <b>one of them can never be seen</b>.</p>
<h2>Then compare with others?</h2>
<p>That is all one can do. But with whom? Those who take a course are perhaps more ambitious. They would earn more anyway. Then one sees two things at once: what the course has done, and what was there before.</p>
[[sim:curtain]]
<h2>Why the lot helps</h2>
<p>A lot does not make the hidden result visible. It does something almost as good: it makes the two groups <b>alike on average</b>, so that one can stand in for the hidden results of the other. For a single person we still know nothing. For the average we know what we wanted.</p>
<h2>Three things people get wrong</h2>
[[mis:I felt better afterwards, so it helped me.||The comparison is not with before. It is with today, without the treatment, and nobody has seen that.
The course works for everyone, since the average is positive.||It can help some and harm others. The average does not show it.
With enough data one can calculate the hidden results.||More data of the same kind only repeat the same gap. What is missing is a reason why the others may stand in.]]''',
master=r'''
<h2>Take apart what one sees</h2>
<p>Write Y₁ for the result with the treatment and Y₀ for the one without. Then the comparison of two groups falls into two parts.</p>
[[eq:\underbrace{E[Y_1\mid T]-E[Y_0\mid C]}_{\text{what one sees}}=\underbrace{E[Y_1-Y_0\mid T]}_{\text{effect on the treated}}+\underbrace{E[Y_0\mid T]-E[Y_0\mid C]}_{\text{difference from the start}}||T: those who were treated. C: the others. The last part contains a result that nobody has seen, the one of the treated without the treatment.]]
[[code:r6_1||Eight people, both results]]
<p>The course brings each of them something between 0 and 5. If the strong ones take it, one sees 12. If the weak ones take it, one sees minus 8. In both cases every number was measured correctly. Only when the lot decides does the second part vanish, on average over all 70 ways of drawing.</p>
<h2>If there was no lot</h2>
<p>Sometimes one knows what decided about taking part. Then compare <b>only those who are alike in it</b>.</p>
[[code:r6_2||When one may compare all the same]]
<p>All together one sees 9. Among the keen it is about 3, among the others, too, and this is right. But the last line is the warning: if something decides that is not in the table, the result is wrong again, and looks just as good.</p>
<h2>What you must believe</h2>
<ul><li><b>Among those who are alike in the table, taking part is as good as drawn.</b> The data cannot show this. One needs knowledge about how it came about.</li><li><b>In each group there are both kinds.</b> If all of the keen take part, nobody can stand in for them.</li><li><b>My treatment does not change your result.</b> With infections or in a small labour market, it does.</li></ul>
<h2>Exercises</h2>
[[ex:Three people with (with, without): (9, 7), (6, 6), (4, 1). What is the average effect?||(2 + 0 + 3) / 3 = 1.67.]]
[[ex:The treated have a mean of 14, the others 10. Without treatment the treated would have had 12. How large is the effect on them, how large the difference from the start?||2 and 2. Together 4, as one sees.]]
[[ex:Everybody who asks for a place gets it. Which stand-in is missing?||Somebody who asked and got none. A waiting list drawn by lot would provide him.]]''',
discover=r'''
<h2>The question</h2>
<p>In the 1970s a programme in the USA gave people who had long been without work a job with support for 9 to 18 months. Who got a place was drawn by lot. So one knows the answer. Then researchers did something unkind: they threw away the lot’s comparison group, took people from a general survey instead, and looked whether the usual methods would find the known answer.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The truth</b>, as far as it can be had: the difference between those who were drawn and those who were not.</li><li><b>The usual situation:</b> the same 185 people against 429 people from the survey.</li><li><b>Guess:</b> does the course look useful or harmful there?</li></ol>
[[code:r6_3||The known answer, hidden]]
<h2>Read the result carefully</h2>
<p>By lot, the programme brought about 1,790 dollars in the year 1978. Against the survey it seems to have <b>cost</b> 635. The table shows why: the people of the survey were married more often, and had earned more than twice as much in 1974. They were never in the same situation.</p>
<p>If one allows for the six things that are in the table, one gets about 1,600 with a straight formula and 1,440 with three similar people for each. That is close to the lot. But one knows it only <b>because the lot exists</b>. Without it, all four numbers would lie on the table side by side, and each would have its defenders.</p>
<h2>Try to break it</h2>
<ul><li>Take one twin, or ten, instead of three. How much does the answer move?</li><li>Leave out the earnings of 1974. Which of the two methods suffers more?</li></ul>
<h2>Limits</h2>
<ul><li>Even the lot’s number is uncertain. With 445 people, its 95% range goes from about 500 to 3,100 dollars.</li><li>It is one programme, for one group of people, half a century ago. In the file, 84% of those who were invited are black, but only 20% of the survey. This says who was looked for at that time, and nothing else.</li><li>Others chose different people from the same studies and got much worse results. The method had luck here, too.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Think of a decision that you are glad about. Describe the hidden result as exactly as you can. What would have to be true for the decision to have done nothing?</li><li>Look for a headline with “thanks to”. Who stands in for the hidden result there?</li><li>In your school or at work something is being introduced everywhere at once. How could one have introduced it so that one learns something?</li></ol>''',
papers=["rubin1974","holland1986","dehejia1999"],film=F("The other track"),quiz="")

L["c9"]=dict(
lead="A wrong program does not look wrong. It answers quickly, politely and with many decimals. So one has to ask it questions whose answers one already knows.",
data=[],
understand=r'''
<h2>A number without a unit</h2>
<p>In September 1999 a spacecraft arrives at Mars after nine months. It is to fly past at a height of 226 kilometres and slip into an orbit. It disappears behind the planet, and nobody ever hears from it again.</p>
<p>The investigation found no broken part. One program on the ground had calculated the small pushes of the engines in <b>pounds of force</b>, times seconds. The next program expected <b>newtons</b>. The numbers were too small by a factor of 4.45. Nothing complained, because a number without a unit always fits. Later calculations put the craft at 57 kilometres. Below 80 it could not survive.</p>
<p>Every single program had done what it was told. The mistake lay <b>between</b> them.</p>
<h2>Three questions to a program</h2>
<ul><li><b>Does it give the known answer</b> where I can calculate by hand?</li><li><b>What happens at the edges?</b> With nothing, with one, exactly at the limit, with a wrong unit?</li><li><b>Would my tests notice it</b> if there were a mistake?</li></ul>
<p>The last question is the one that is forgotten most often. One can answer it: put in mistakes on purpose, and count how many the tests find.</p>
[[sim:mutants]]
<h2>Three things people get wrong</h2>
[[mis:It runs without an error message, so it is right.||The program for Mars ran without an error message, too.
All tests are green.||Then no test has found a mistake. Perhaps none has looked.
I test at the end.||At the end you no longer know which of the hundred changes it was. Test each one, as long as it is small.]]''',
master=r'''
<h2>Say what must always hold</h2>
<p>An example tests one case. A <b>property</b> tests all of them at once: whatever the numbers are, at most half of them lie below the middle value, and if one turns all signs round, the middle value turns its sign, too. Then the computer looks for a case against it.</p>
[[eq:\forall x:\ \text{promise}(f,x)\ \text{holds}||For all inputs x the program f keeps its promise. A single counterexample is enough to refute it.]]
[[code:c9_1||The computer looks for a mistake]]
<p>The example 3, 1, 2 was harmless. At its first attempt chance finds a case that breaks the promise. Then the program makes the case smaller, as long as the mistake remains: from [69, 53] to [0, 1]. Now one sees it at a glance. With an even number of values the program takes the upper one, and not the middle between the two.</p>
<h2>An answer from outside</h2>
<p>Programs talk to each other through an <b>API</b>: one asks in a fixed form and gets an answer in a fixed form. Outside, everything can happen that never happens at home. The server is busy. The answer comes in pages. The unit changes.</p>
[[code:c9_2||Careless and careful]]
<p>The careless version runs without complaint and gives 6.00. The careful one asks again when nobody answers, turns all pages, looks at the unit and <b>stops loudly</b> if it does not know it. It gives 31.50.</p>
<h2>What you must believe</h2>
<ul><li><b>The known answers are really right.</b> A test copied from the output of the program only proves that nothing has changed.</li><li><b>The tests run every time,</b> without anybody having to think of it.</li><li><b>Tests show mistakes. They never prove that there are none.</b></li></ul>
<h2>Exercises</h2>
[[ex:A program gives 4.45 times as much as expected. What do you look for?||For a unit: 1 pound of force is 4.448 newtons.]]
[[ex:Name three edges for a function that calculates the mean of a list.||An empty list, a single value, a list with a missing value.]]
[[ex:A mistake appeared somewhere in 500 changes. How many tests at most, if you halve each time?||9, because 2⁹ = 512.]]''',
discover=r'''
<h2>The question</h2>
<p>Many teams measure how many lines of a program are run by the tests, and are proud of 100%. What is this number worth?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The program:</b> the price of a ticket. Small children free, children and students 8, from 65 on 9, on Mondays 2 less.</li><li><b>The mistakes:</b> twelve small ones, each put in on purpose: &lt; becomes ≤, or becomes and, 12 becomes 13.</li><li><b>Guess:</b> three tests run every line. How many of the twelve do they notice?</li></ol>
[[code:c9_3||Twelve planted mistakes]]
<h2>Read the result carefully</h2>
<p>Three tests, every line has run, and still <b>5 of the 12 mistakes are alive</b>. Two more tests, on both sides of each rule, find one more. What is left always sits at the same place: exactly on the border. Is somebody of 18 a child? Is somebody of 65 old? Only a test that stands on the border can tell.</p>
<p>So the edge is no fussy detail. Mistakes live there, because it is where people have not decided what they mean.</p>
<h2>Try to break it</h2>
<ul><li>Build a thirteenth mistake that the last seven tests do not notice. Which test is missing?</li><li>Are there changes that no test could ever notice, because the program remains the same?</li></ul>
<h2>Limits</h2>
<ul><li>Planted mistakes are small. Real ones are often larger: the wrong question, a forgotten case, two programs that misunderstand each other.</li><li>A test knows only what somebody has thought of. For everything else one needs a second pair of eyes.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a table of yours with a formula. Put in values for which you know the answer. Then an empty one, a zero, a negative one.</li><li>Look for a number in your work that has no unit. Who would notice if it were wrong by a factor of 4.45?</li><li>Write three sentences that must always hold for your last program.</li></ol>''',
papers=["miller2006","demillo1978","claessen2000"],film=F("A number without a unit"),quiz="")

L["d9"]=dict(
lead="Try enough models, and one of them will look wonderful. That it won is a fact. That it will win again is a hope, and one can measure how much of it is justified.",
data=[],
understand=r'''
<h2>The top of the list</h2>
<p>A competition. There are 4,000 questions, each with yes or no as the answer. Whoever hands in answers sees at once how many of the first 2,000 are right, on a public list. The other 2,000 are counted at the end, and only they decide.</p>
<p>One player knows nothing at all. He tosses coins for all 4,000 answers and hands them in. If the list shows more than 50%, he keeps the sheet. If not, he throws it away. After a thousand attempts he takes, for each question, the answer that is on most of the sheets he has kept.</p>
<p>He is at the top of the list. <b>66% right.</b> On the day of the decision he has 51%. He has learned nothing about the questions. He has learned something about the list.</p>
[[sim:board]]
<h2>The exam must not be used for practice</h2>
<p>Whoever chooses between models does the same, without noticing. He tries forty settings and takes the one with the best score. This score has two parts: how good the model is, and how much luck it had. The winner had <b>more luck than the others</b>. That is one of the reasons why it won.</p>
<p>So one divides the data. One part to learn from. One part to choose with. And one part that nobody looks at until the end.</p>
<h2>Three things people get wrong</h2>
[[mis:I have tested it on data it had never seen.||And then changed it and tested again? By the tenth time, <b>you</b> have seen them.
The best score wins.||If two are equally good within the scatter, take the simpler one.
Cross-validation gives an honest number.||For a single model, almost. For the winner of many, it is too friendly.]]''',
master=r'''
<h2>Every part is the exam once</h2>
<p>If data are scarce, one does not want to put half of them aside. So divide them into ten parts. Learn from nine and test on the tenth. Do that ten times, and each part has been the exam once.</p>
[[eq:\mathrm{CV}(\lambda)=\frac1K\sum_{k=1}^{K}\text{error}_k\big(\hat f_{-k}^{\,\lambda}\big)||Lambda: the setting. The model has learned without part k and is tested on part k. Then take the mean.]]
[[code:d9_1||How flexible may the curve be?]]
<p>On its own points the curve gets better with every degree. That is why this column is worthless. The cross-validation has a valley. Its lowest point is at degree 5, but degree 3 is hardly worse, within one standard error. Here the simple one is really the better: on 5,000 new points it is wrong by 0.174, and the winner by 0.213.</p>
<h2>How much luck has the winner?</h2>
[[code:d9_2||Forty settings, and pure noise]]
<p>There is nothing to be found in these data. The best of the forty settings still reports 57%. If one puts a second cross-validation around the whole choice, so that the choosing is tested, too, one gets 51%. That is a coin.</p>
<p>The second part is about searching. If only one of two dials matters, a grid of 5 by 5 tries just five values of it. Twenty-five points drawn by lot try twenty-five. That is why chance often searches better.</p>
<h2>What you must believe</h2>
<ul><li><b>The parts do not know each other.</b> Two pictures of the same patient belong into the same part, and in time one always learns from the past.</li><li><b>Everything that looks at the answers is inside:</b> choosing columns, too.</li><li><b>The measure is the one that counts later.</b></li></ul>
<h2>Exercises</h2>
[[ex:Ten parts, 8 settings. How many models have to be learned?||80, and one more with the chosen setting on all data.]]
[[ex:Setting A has an error of 0.20 with a standard error of 0.02, the simpler B 0.215. Which one do you take by the rule of one standard error?||B, because 0.215 is below 0.22.]]
[[ex:You try 20 coins on 100 questions. Is 60% for the best one remarkable?||No. The standard deviation is 5 points, and the best of 20 is on average almost two of them above 50.]]''',
discover=r'''
<h2>The question</h2>
<p>How quickly is a test used up? Each look at it costs a little. With a public list one can watch how that happens, because one also has the hidden answers.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The player:</b> he knows nothing. So everything above 50% is luck that he has collected.</li><li><b>The strategy:</b> keep each sheet that the list praises, and let the kept ones vote.</li><li><b>Guess:</b> after 100 attempts, where is he on the list, and where in the end?</li></ol>
[[code:d9_3||A thousand sheets]]
<h2>Read the result carefully</h2>
<p>After 100 attempts 55.7%, after 300 already 58.9%, after 1,000 even 66.3%. On the hidden answers it stays at about 50% the whole time. No single attempt was dishonest. Each one only answered a small question: “A little better or a little worse?” Together, the answers have given away the exam.</p>
<p>From this follows a rule that can be calculated: the damage grows with the root of the number of looks, and shrinks with the size of the test. And if the list only answers <b>when the improvement is large enough</b>, or adds a little noise to its answers, it lasts much longer.</p>
<h2>Try to break it</h2>
<ul><li>Let the list only show whole per cent. How far does the player get now?</li><li>Give him a little knowledge: each answer is right with 52%. How much of his score is real then?</li></ul>
<h2>Limits</h2>
<ul><li>Hardly anybody hands in coins. Real models resemble each other, and real damage is therefore smaller than here.</li><li>Our hidden answers come from the same world as the public ones. Later, the world changes as well.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Think of the last thing you improved step by step. What did you measure with, and how often did you look?</li><li>Take a list of the best (schools, funds, films). Look up the first ten again a year later. Where are they now?</li><li>Before you start your next project, put a tenth of the data into a file with another name, and write down who may open it, and when.</li></ol>''',
papers=["varma2006","bergstra2012","dwork2015"],film=F("The top of the list"),quiz="")

L["a2"]=dict(
lead="At the end of a long chain, something is wrong. Who is to blame, and how much? Whoever can calculate that can learn.",
data=[],
understand=r'''
<h2>The blame runs backwards</h2>
<p>Look into a clock. One wheel drives the next, and that one the next. At the end a hand shows the time, and it is a little wrong. By how much must you turn the <b>first</b> wheel?</p>
<p>You need not try it out. If the first wheel moves the second one three times as far, and this one moves the hand twice as far, then the hand moves six times as far as the first wheel. <b>The ratios multiply.</b> And you can calculate that from the hand backwards, one wheel after the other.</p>
<p>A neural network is such a clock with very many wheels. Each number in it is a wheel: a <b>weight</b> that says how strongly one cell listens to another. At the beginning they are all chosen by chance, and the answer is nonsense.</p>
<h2>How it learns</h2>
<ol><li><b>Forwards:</b> an example runs through the network, and an answer comes out.</li><li><b>Compare:</b> how wrong is it?</li><li><b>Backwards:</b> pass the blame from layer to layer, until every weight has its share.</li><li><b>Turn:</b> every weight a little against its blame. Then the next example.</li></ol>
[[sim:blame]]
<p>In each layer the blame is multiplied by a number. If it is always below one, nothing is left at the beginning. If it is always above one, it becomes gigantic. For many years deep networks failed at just this.</p>
<h2>Three things people get wrong</h2>
[[mis:It works like the brain.||The word “neuron” comes from there. Whether the brain passes blame backwards is an open question.
The computer tries out every weight.||With a million weights that would be a million runs for a single step. Backwards, one needs about one.
More layers are always better.||Only if the blame gets through all of them.]]''',
master=r'''
<h2>The chain rule, read from the end</h2>
[[eq:\frac{\partial E}{\partial w}=\frac{\partial E}{\partial a}\cdot\frac{\partial a}{\partial z}\cdot\frac{\partial z}{\partial w}||How does the error react to the weight? Multiply: error to output, output to sum, sum to weight.]]
[[code:a2_1||Three steps, by hand]]
<p>The program calculates the blame of the weight as 0.960. Then it checks this by trying: it turns the weight a tiny bit and looks at what happens to the error. The same number. Do this whenever you write such a program yourself.</p>
<h2>Why the bend is needed</h2>
<p>Each layer adds up and then <b>bends</b>. Without the bend, a hundred layers would be no more than one: sums of sums are sums. With it, a network can learn shapes that no straight line can.</p>
[[code:a2_2||Inside or outside the ring]]
<p>For points inside a ring, a straight line is right in 62% of the cases. So is somebody who always says “outside”. Four cells suffice for 96%: four bent lines that together enclose the ring. The line with <code>back</code> is the whole secret. It hands the blame of the answer back to the cells.</p>
<h2>What you must believe</h2>
<ul><li><b>Small steps.</b> The slope is only right close by. Too large a step jumps over the valley.</li><li><b>Everything has a slope.</b> A hard yes or no passes no blame on.</li><li><b>The error measures what one wants.</b> The network lowers this number, and nothing else.</li></ul>
<h2>Exercises</h2>
[[ex:The first wheel moves the second by a factor of 3, this the third by 0.5, this the hand by 4. How far does the hand move for one step of the first?||3 · 0.5 · 4 = 6.]]
[[ex:The sigmoid bend has a slope of at most 0.25. How much blame is left at most after 10 layers with weights of 1?||0.25¹⁰, about one millionth.]]
[[ex:Error (w · 2 − 6)², w = 2. In which direction and how large is the slope?||2 · (4 − 6) · 2 = −8. So increase w.]]''',
discover=r'''
<h2>The question</h2>
<p>The method was described in a famous paper in 1986. Yet only after 2006 did people succeed well with networks of many layers. One reason can be measured: how much of the blame arrives at the beginning at all?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The network:</b> 20 layers with 100 cells each, weights drawn by chance.</li><li><b>The measure:</b> the typical size of the blame at the first layer, divided by that at the last.</li><li><b>Guess:</b> what does it do to this number if one makes all weights 1.4 times as large?</li></ol>
[[code:a2_3||Twenty layers]]
<h2>Read the result carefully</h2>
<p>With the old sigmoid bend, less than a trillionth is left. The first layers learn practically nothing, and nobody sees it, because no error message appears. With the simple bend called ReLU, a thousandth is left if the weights have the size 1, and a thousandfold comes out if they have the size 2. In between, at the root of 2, the blame comes through <b>unchanged</b>.</p>
<p>The reason is simple. ReLU sets about half of the values to zero. So on average the square of the blame is halved in each layer, and a factor of 2 in the square makes up for it. Such a small calculation decides whether a large network learns or not.</p>
<h2>Try to break it</h2>
<ul><li>Take 50 layers instead of 20. Which of the six lines still works?</li><li>Let each layer also pass its input on unchanged (<code>h = h + f(h @ w)</code>). What happens to the blame then?</li></ul>
<h2>Limits</h2>
<ul><li>We measure only the start. During learning the weights change, and with them the blame.</li><li>That blame arrives does not yet mean that something useful is learned.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a recipe that has gone wrong. Walk from the taste back to the ingredients. At which step would a small change have done the most?</li><li>Calculate three steps by hand with the first program, and check them by trying.</li><li>Look for a chain in your work in which information comes back from the end to the beginning. How much of it arrives?</li></ol>''',
papers=["rumelhart1986","glorot2010","lecun2015"],film=F("The blame runs backwards"),quiz="")
