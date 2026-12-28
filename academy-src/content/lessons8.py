"""The remaining lessons, fifth part: sampling, study design, features and leaks, honest charts, optimization. Same form as lessons7.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts7.py
L["s5"]=dict(
lead="To know how the soup tastes, one spoon is enough, whether the pot is small or large. But only if somebody has stirred it first.",
data=[],
understand=r'''
<h2>Two million answers</h2>
<p>In 1936 an American magazine wanted to know who would win the presidential election. It sent out ten million ballots, and more than two million came back. Nobody had ever asked so many people. The result: a clear defeat for Roosevelt, with 43% of the votes for the two leading men.</p>
<p>He got 62%. At the same time George Gallup, with a far smaller sample, had named the right winner.</p>
<p>People like to say that the magazine had only asked the rich, those with a telephone and a car. That is only part of the story. Later studies show something simpler: <b>the two sides did not answer equally often.</b> Those who wanted a change sent the card back. The others threw it away.</p>
[[sim:poll]]
<h2>Why a thousand are enough</h2>
<p>Stir the pot, and one spoon tells you everything. Stirring means <b>drawing by lot</b>: everybody has the same known chance to be asked. Then a thousand answers are exact to about three points. It hardly matters whether they speak for a town or for a continent.</p>
<p>Without the lot, no size helps. Two million crooked answers give a crooked result, only with more decimal places.</p>
<h2>Three things people get wrong</h2>
[[mis:A large country needs a large sample.||The number of those asked counts, and hardly ever the size of the country.
Many answers are good answers.||Ask first who did not answer, and why.
The margin of error covers all errors.||It covers only the luck of the draw. It says nothing about people who hang up.]]''',
master=r'''
<h2>A number and its fence</h2>
[[eq:\hat p\pm1.96\sqrt{\frac{\hat p(1-\hat p)}{n}}||Take the share in the sample. Add and subtract about two standard errors. For a thousand answers that is about three points.]]
[[code:s5_1||Two thousand polls of the same country]]
<p>The interval is not a promise about this one poll. It is a promise about the method: of a hundred such fences, about 95 enclose the truth. Which ones, nobody knows. And look at the lower table. A town of 5,000 and a country of 100 million need almost the same sample.</p>
<h2>Guessing well</h2>
<p>An estimator is a rule that turns data into a guess. There are always several. During the Second World War, statisticians in London had to find out how many tanks a factory built. They had only the serial numbers of a few captured ones.</p>
[[eq:\hat N=m\left(1+\frac1k\right)-1||The largest number seen, plus the average gap between the numbers. Here k is how many you have seen.]]
[[code:s5_2||How many machines are there?]]
<p>The largest number alone is always too small. Twice the mean is right on average, but in one of five cases it names fewer machines than a number that one has seen. The third rule is right on average <b>and</b> scatters least. These are the two questions to every estimator: is it off on average, and how much does it scatter?</p>
<h2>What you must believe</h2>
<ul><li><b>The lot has decided</b> who is asked, and not the telephone, the time of day or the person’s mood.</li><li><b>Those who do not answer are like those who do.</b> If not, one must know how they differ and weight the answers.</li><li><b>The answers are true,</b> and the question pushed nobody.</li></ul>
<h2>Exercises</h2>
[[ex:A poll of 1,600 people finds 50%. How large is the margin of error?||1.96 · √(0.25 / 1600) = 2.45 points.]]
[[ex:How many people do you need for a margin half as large?||Four times as many: 6,400.]]
[[ex:You see the numbers 12, 40, 55 and 80 on four taxis of a town. How many taxis are there?||80 · (1 + 1/4) − 1 = 99.]]''',
discover=r'''
<h2>The question</h2>
<p>How many people drawn by lot are the two million answers of 1936 worth? The magazine published its counts. The result of the election is known. Nothing more is needed.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What do we compare?</b> The error of the poll with the error that a sample of n people drawn by lot makes on average.</li><li><b>Which votes?</b> Only those for the two leading men, in the poll and in the election.</li><li><b>Guess:</b> a hundred thousand? A thousand?</li></ol>
[[code:s5_3||What two million answers were worth]]
<h2>Read the result carefully</h2>
<p>Six. Six people drawn by lot are off by just as much on average. According to its own margin of error, the poll was exact to 0.06 points. It was wrong by 19 points, three hundred times as much.</p>
<p>And it does not take much for that. Suppose the ten million cards had gone to a perfect picture of the voters. If 16% of one side answer, and 34% of the other, exactly these counts come back. Nobody lied, and nobody made a mistake in counting.</p>
<h2>Try to break it</h2>
<ul><li>What if the two sides had answered with 22% and 26%? How many people drawn by lot would the poll be worth then?</li><li>Change the truth in the first program to 5%. Does the interval still hit in 95 of 100 cases when only 100 people are asked?</li></ul>
<h2>Limits</h2>
<ul><li>We have assumed that the addresses were a perfect picture. They were not. Both mistakes worked together, and later studies disagree about their shares.</li><li>Today only a few percent of those called answer. Polls live from weighting, and that rests on assumptions.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a survey in the news. How many were asked? How many of them answered? Who drew them?</li><li>Ask ten people whom you meet about their favourite season. Who had no chance to be asked by you?</li><li>Count beans in a jar without emptying it: mark 30, mix, draw 30. How many are marked?</li></ol>''',
papers=["lusinchi2012","ruggles1947","meng2018"],film=F("Two million answers"),quiz="")

L["r4"]=dict(
lead="Some experiments must never be made. You cannot order people to smoke for thirty years. Then only one thing remains: look very carefully at what the world has done by itself.",
data=[],
understand=r'''
<h2>A question at the bedside</h2>
<p>London, 1948. Lung cancer has become many times as frequent within a generation. Some suspect the exhaust of cars, some the new tar on the roads. Nobody knows. Following thousands of healthy people for decades would take too long.</p>
<p>Richard Doll and Austin Bradford Hill turned the question round. They began <b>at the end</b>. Interviewers went into twenty hospitals and asked patients with lung cancer about their lives. For each of them they asked a second patient of the same sex and about the same age, who lay in the same hospital with another illness.</p>
<p>Of 649 men with lung cancer, 2 had never smoked. Of 649 others, 27.</p>
[[sim:design]]
<h2>Three ways of watching</h2>
<ul><li><b>A single picture.</b> Ask everybody today. It is quick, but nobody knows what came first.</li><li><b>Forwards.</b> Follow healthy people and wait. Clean, but slow, and useless for rare diseases.</li><li><b>Backwards.</b> Start with the sick and ask about their past. Quick, and made for rare diseases. But memory can deceive, and everything depends on whom you compare with.</li></ul>
<h2>Watching is not enough. You must also measure</h2>
<p>If your scales show something different every day, you will not see what the bread does. A bad instrument does not invent connections. It <b>washes them out</b>.</p>
<h2>Three things people get wrong</h2>
[[mis:Without an experiment nothing can be learned.||That smoking harms was found by watching, many times and in many ways.
The comparison group is a formality.||It is the study. A wrong one creates a result out of nothing.
Errors of measurement cancel out.||In the mean, yes. In a connection they do not: it becomes weaker.]]''',
master=r'''
<h2>Counting backwards</h2>
<p>Someone who starts with the sick cannot say how likely it is to fall ill. He has chosen himself how many sick people are in the study. But one number survives being turned round:</p>
[[eq:\text{OR}=\frac{a/b}{c/d}=\frac{a\,d}{b\,c}||The odds of having smoked among the sick, divided by the odds among the others. It is the same number as the odds of falling ill among smokers, divided by those among non-smokers.]]
[[code:r4_1||London, 1950, calculated again]]
<p>The odds ratio is 14, but the fence is wide, from 3 to 59. The reason is the two men who had never smoked. The second table is therefore more important. More cigarettes, higher odds, step by step. An error of selection would have to imitate this staircase, too.</p>
<h2>Forwards or backwards?</h2>
[[code:r4_2||The same rare disease, two designs]]
<p>With a thousand people followed for a year, three of four studies would not see a single case. The same thousand, asked backwards, find the factor five quite exactly. If the disease is rare, the odds ratio is almost the same as the ratio of the risks.</p>
<h2>What you must believe</h2>
<ul><li><b>The others come from the same people</b> as the sick ones. If they had fallen ill, they would be in your study.</li><li><b>Both groups were asked in the same way.</b></li><li><b>There is no third thing</b> behind both, or you have measured it. More about this in the lesson on causal graphs.</li></ul>
<h2>Exercises</h2>
[[ex:Of 100 sick people 60 drank from the well, of 100 healthy ones 20. How large is the odds ratio?||(60/40) / (20/80) = 1.5 / 0.25 = 6.]]
[[ex:A disease hits 1 in 10,000 a year. How many people must be followed for a year to expect 20 cases?||200,000.]]
[[ex:Measured values scatter as much by error as by real differences. What happens to the slope?||It is halved: 1 / (1 + 1).]]''',
discover=r'''
<h2>The question</h2>
<p>What does a bad instrument do to a true connection? We invent people in whom one more gram of salt raises the blood pressure by exactly 2 points. Then we measure the salt badly.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is an error here?</b> Somebody eats 9 grams a day on average, but on the day of the study it was 13.</li><li><b>What do we compare?</b> The slope that we put in with the slope that we find.</li><li><b>Guess:</b> does the error make the result larger, smaller, or only less certain?</li></ol>
[[eq:b_{\text{found}}=b\cdot\frac{\sigma_x^2}{\sigma_x^2+\sigma_e^2}||The true slope, times the share of the scatter that is real. This share is called reliability.]]
[[code:r4_3||Salt, measured on one day]]
<h2>Read the result carefully</h2>
<p>If the error scatters twice as much as the people, a slope of 2 becomes 0.4. A large sample does not help: here 20,000 people were measured. The study would report with great certainty that salt hardly matters.</p>
<p>The repair is cheap. Measure some of the people a second time. How well the two measurements agree is just the share that is real. Divide by it, and the 2 comes back. Errors in the <b>result</b> do no such harm. They only make everything less certain.</p>
<h2>Try to break it</h2>
<ul><li>Let people who eat a lot of salt report too little. Does the repair still work?</li><li>Take the mean of 2, 4 and 16 days. When is it worth asking once more?</li></ul>
<h2>Limits</h2>
<ul><li>Our salt is invented. In real blood pressure studies the same effect was found: with corrected values, the connection with strokes and heart attacks was about 60% stronger.</li><li>Doll and Hill asked about memories. Their check: patients who had wrongly been taken for lung cancer patients had reported habits like the healthy ones. So the interviewers had not heard what they expected.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Measure the same thing ten times: your pulse, a room, a spoon of flour. How large is your own error?</li><li>Look for a study in the news. Did it go forwards, backwards, or was it a single picture?</li><li>You want to know whether a playground causes accidents. Whom do you compare with whom?</li></ol>''',
papers=["doll1950","doll1954","macmahon1990"],film=F("The question at the bedside"),quiz="")

L["d3"]=dict(
lead="A model learns whatever helps it to be right. If the answer is hidden somewhere in the data, it will find it. And it will not tell you.",
data=[],
understand=r'''
<h2>Perfect until Monday</h2>
<p>A model looks at X-ray pictures of lungs and says who is ill. In the test it is right in almost all cases. Then it is sent to another hospital, and it is right far less often.</p>
<p>What had happened? The pictures of the sick came from one collection, those of the healthy from another. The model had not looked at the lung. It had recognised the <b>hospital</b>: by letters in the corner, by the way the shoulders were held. Researchers found just this in 2021 in systems for the detection of Covid.</p>
[[sim:peek]]
<h2>What the model is allowed to know</h2>
<p>Imagine the moment in which the forecast is needed. What do you know <b>then</b>? Everything else must stay outside. If something from later gets in, one calls it a <b>leak</b>.</p>
<ul><li><b>From the future.</b> “Number of reminders sent” is no help in deciding who will pay late. Reminders are the result.</li><li><b>From the test.</b> Whoever chooses the best columns with all rows has already looked at the answers.</li><li><b>From twins.</b> Ten pictures of the same patient, eight for learning and two for the test. Then one recognises the patient and not the illness.</li></ul>
<h2>The other half: saying it well</h2>
<p>A column that a model understands is called a <b>feature</b>. For us 23 o’clock and midnight are neighbours. For a model they are 23 apart, unless we show it a clock.</p>
<h2>Three things people get wrong</h2>
[[mis:The test was separated, so the result is fair.||Only if really nothing went across, not even in the choice of columns.
99% right is a success.||It is a reason to look for the leak.
More features are better.||Each one is a further door through which something can leak.]]''',
master=r'''
<h2>The same line, with better words</h2>
<p>Bicycles on a bridge. The model is always the same simple one, a weighted sum. Only what we tell it changes.</p>
[[eq:h\ \mapsto\ \left(\sin\frac{2\pi h}{24},\ \cos\frac{2\pi h}{24}\right)||The hour becomes a place on the clock face. Now 23 and 0 are neighbours again.]]
[[code:d3_1||From 4% to 91% with the same model]]
<p>The hour as a number explains 4%. As a clock 22%, with finer hands 64%, and if working days and weekends have their own clock, 91%. None of it came from a cleverer model. All of it came from someone who knows how a city lives.</p>
<h2>A disease that does not exist</h2>
[[eq:\text{choose}\ \to\ \text{learn}\ \to\ \text{test}\qquad\text{all three inside each division}||Whatever has seen the answers belongs to learning. The choice of columns has seen them.]]
[[code:d3_2||Pure noise, and 90% right]]
<p>There is nothing to find here, and still the model is right in 90% of the cases. Among 5,000 columns of noise some fit the 60 patients by accident. They were chosen with the test patients, and so they fit those, too. On Monday new patients come, and it is a coin.</p>
<h2>What you must believe</h2>
<ul><li><b>The test is like the use.</b> New patients, new hospitals, later days.</li><li><b>Every column existed at the moment of the forecast,</b> with exactly this value.</li><li><b>Everything that learns, learns only from the training rows:</b> means, scales, the filling of holes, the choice of columns.</li></ul>
<h2>Exercises</h2>
[[ex:You want to forecast who will cancel a contract. Is “date of the last call to customer service” a good column?||Only as it was known on the day of the forecast. If the call was the cancellation, it is a leak.]]
[[ex:Where on the clock is 6 o’clock in the morning, as (sine, cosine)?||(1, 0): a quarter of the way round.]]
[[ex:1,000 pictures of 100 people. How do you divide them?||By people: all pictures of one person go to the same side.]]''',
discover=r'''
<h2>The question</h2>
<p>How much does a test exaggerate if the same people are on both sides? And what does a model do if a mark in the picture is easier to read than the lung?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>First world:</b> 100 patients with ten pictures each. The illness leaves no trace at all. Anything above 50% is a mistake.</li><li><b>Second world:</b> the lung shows a little. A mark of the hospital shows more, but only in this collection.</li><li><b>Guess:</b> how right is the first model if the pictures are divided by lot?</li></ol>
[[code:d3_3||The patient, the lung and the mark]]
<h2>Read the result carefully</h2>
<p>100% right, and nothing learned about the illness. The model finds the most similar picture, and that is another one of the same patient. If one divides the patients instead of the pictures, the coin remains.</p>
<p>In the second world the model with the mark is better, 95% against 63%, as long as one tests in the same hospitals. In the new hospital it falls to 50%, and the modest model is still at 64%. The better number belonged to the worse model.</p>
<h2>Try to break it</h2>
<ul><li>Let the mark agree in only 70% of the cases. Does the model still rely on it?</li><li>Choose the ten best of 50 columns of noise instead of 5,000. How large is the exaggeration now?</li></ul>
<h2>Limits</h2>
<ul><li>Our worlds are invented and know the truth. In real data one often finds a leak only when it goes wrong.</li><li>Two researchers collected such cases in 2023: at least 294 papers from 17 fields were affected. In one of these fields, once corrected, the complex models were no better than simple old ones.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a table that you know. Write next to each column when its value becomes known.</li><li>Think of three features for “How long will I need to get to work today?” that you know before you leave.</li><li>Find a report about a model with over 95% right answers. Which of the three leaks could be in it?</li></ol>''',
papers=["kapoor2023","degrave2021","ambroise2002"],film=F("Perfect until Monday"),quiz="")

L["c7"]=dict(
lead="Every number in a chart can be right, and the chart can still say something false. A picture speaks to the eye before the reader has read a single number.",
data=["gapminder.csv"],
understand=r'''
<h2>Four percent, or five times as much?</h2>
<p>Last year 50 people out of 100 were satisfied. This year it is 54. Draw two bars. If the axis begins at 0, they are almost equally high. If it begins at 49, the second bar is five times as high as the first.</p>
<p>No number is wrong. The axis is even labelled correctly. And whoever glances at it takes home that everything has changed.</p>
[[sim:honest]]
<h2>What the eye can do, and what it cannot</h2>
<p>In 1984 two statisticians, William Cleveland and Robert McGill, let people compare amounts in charts. The eye is good at some tasks and bad at others:</p>
<ul><li><b>Very good:</b> positions along a common line. That is why points and bars work.</li><li><b>Fair:</b> lengths without a common line, angles.</li><li><b>Poor:</b> areas. We underestimate how much larger a circle is.</li></ul>
<h2>What makes a chart true</h2>
<ul><li><b>The ink follows the number.</b> Twice as much is twice as long.</li><li><b>One sees what was measured,</b> not only a mean on a stick.</li><li><b>The comparison is fair:</b> same units, same period, and the words say what is missing.</li></ul>
<h2>Three things people get wrong</h2>
[[mis:Every axis must begin at zero.||Every bar must. A line or a point shows a position, and there a narrow window can be right. For body temperature, zero would be nonsense.
A chart is neutral.||Somebody has chosen the window, the order and the colour. Say why.
The more beautiful, the better.||The eye should land on the difference and not on the decoration.]]''',
master=r'''
<h2>How much does a picture lie?</h2>
[[eq:\text{lie factor}=\frac{\text{difference in the picture}}{\text{difference in the data}}||The designer Edward Tufte’s measure: how much larger is the change that one sees than the change that there is? For an honest chart it is 1.]]
[[code:c7_1||50 and 54, drawn four times]]
<p>Cut the axis at 48, and a rise of 8% becomes one of 200%: lie factor 25. The formula also shows where the danger lies. It is small values above the cut that get blown up.</p>
[[eq:\frac{b-s}{a-s}-1\quad\text{instead of}\quad\frac ba-1||Whoever begins the axis at s subtracts s from both bars. Their difference stays the same, their ratio does not.]]
<h2>The same bar, four truths</h2>
[[code:c7_2||Four groups with the same bar]]
<p>Four groups, always with mean 30 and always with the same error bar. As bars they cannot be told apart. As points, one shows two camps, one a single outlier, and one a steady climb. Researchers who looked at 703 papers from leading journals of physiology in 2015 found that most of them showed only bars or lines. With ten people you can simply draw all ten.</p>
<h2>What you must believe</h2>
<ul><li><b>The reader looks for three seconds.</b> What does he take away in this time?</li><li><b>The scale is the message.</b> Choose it by what a large difference would be in this matter.</li><li><b>Not everybody sees your colours.</b> About one in twelve men sees red and green differently. Use brightness, form and words as well.</li></ul>
<h2>Exercises</h2>
[[ex:Two bars, 90 and 93, axis from 88. How much longer does the second one look?||5 / 2 = 2.5 times as long, instead of 3% longer.]]
[[ex:A coin with twice the diameter stands for twice the money. What is wrong?||Its area is four times as large.]]
[[ex:You want to show the temperature of a patient over a week. Should the axis begin at 0?||No. Draw a line from about 35 to 42 degrees, and mark the normal range.]]''',
discover=r'''
<h2>The question</h2>
<p>Has the gap between Africa and Europe become larger or smaller since 1952? We take real figures for 142 countries and ask for two things: how long people live, and how much is produced per person.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is a gap?</b> A difference (“27 years more”) or a ratio (“1.7 times as much”). Decide now which one you would draw.</li><li><b>What stands for a continent?</b> The country in the middle, so that one giant does not decide everything.</li><li><b>Guess:</b> will both measures tell the same story?</li></ol>
[[code:c7_3||Two measures of the same gap]]
<h2>Read the result carefully</h2>
<p>In years of life the gap has hardly changed: 27 years, then 23, then 26 again. As a ratio it has become smaller, from 1.7 to 1.5, because people live longer in both places. In between lies a break: in many African countries AIDS took back what a generation had gained.</p>
<p>Production per person tells another story. In both measures the gap has become much larger, from 5 times to 19 times as much. So “the gap is closing” and “the gap is opening” can both be drawn from one and the same table. Neither chart would contain a false number. An honest one says in its title which gap it means.</p>
<h2>Try to break it</h2>
<ul><li>Begin in 1982 instead of 1952. Which sentence about life expectancy could you write now?</li><li>Take the mean instead of the middle country. Does the story change?</li></ul>
<h2>Limits</h2>
<ul><li>A country in the middle is not a person in the middle. Large and small countries count the same here.</li><li>The table ends in 2007.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a chart with bars in the news whose axis does not begin at 0. Calculate its lie factor.</li><li>Draw the same five numbers once so that they look dramatic, and once so that they look boring. Which version is right for your question?</li><li>Show somebody a chart for three seconds. What does he remember?</li></ol>''',
papers=["cleveland1984","weissgerber2015","correll2020"],film=F("Fifty and fifty-four"),quiz="")

L["m11"]=dict(
lead="Finding a good solution is hard. Knowing that there is no better one is a different art. Sometimes a proof fits on one line.",
data=[],
understand=r'''
<h2>The cheapest food in the world</h2>
<p>In 1945 the economist George Stigler asked: what does it cost at least to feed a person for a year, with everything he needs? He had a list of 77 foods and nine needs. He tried, compared, thought, and found a plan for 39 dollars and 93 cents. There was no way to know whether a cheaper one existed. He wrote that he knew of no direct method.</p>
<p>Two years later there was one. George Dantzig had invented the simplex method, and it needed a test. Nine clerks with desk calculators worked on it for 120 working days. The result was 39 dollars and 69 cents.</p>
<p>So Stigler had been off by 24 cents. The remarkable thing is not the 24 cents. It is that the clerks could say: <b>it does not get any cheaper than this.</b> Nobody would want to eat it, by the way. It was mostly flour, dried beans, cabbage and spinach.</p>
[[sim:diet]]
<h2>Three words</h2>
<ul><li><b>What may I choose?</b> So much bread, so many beans.</li><li><b>What must hold?</b> Enough energy, enough protein, enough iron.</li><li><b>What should be small, or large?</b> The cost.</li></ul>
<p>Whoever has written down these three has stated the problem. Timetables, routes, power stations and the training of a neural network all have this form.</p>
<h2>One valley or many</h2>
<p>If a landscape has only one valley, then the lowest point that you find by walking downhill is the lowest of all. Such landscapes are called <b>convex</b>. In a landscape with many valleys you only know that it goes uphill from where you stand.</p>
<h2>Three things people get wrong</h2>
[[mis:The computer has found the best solution.||It has found one. Ask whether the problem has a single valley, or whether there is a proof.
The best lies somewhere in the middle.||If everything is a straight line, it lies in a corner.
The optimum is what I want.||It is what you wrote down. Stigler’s plan is cheap, and nobody wants it for dinner.]]''',
master=r'''
<h2>Look only at the corners</h2>
[[eq:\min_x\ c^{\mathsf T}x\quad\text{so that}\quad Ax\ge b,\ x\ge0||Choose the amounts x so that the cost is smallest, all needs are covered, and no amount is negative.]]
<p>Straight limits cut out a region with corners. Slide a line of equal cost over it until it only just touches. It touches in a corner, or along an edge that has two corners.</p>
[[code:m11_1||Every corner of a small kitchen]]
<p>Ten corners, four of them allowed, one is the cheapest: 16.5. With 77 foods and nine needs there can be 460 billion corners. The simplex method does not visit them all. It walks from corner to corner, always to a cheaper one.</p>
<h2>Why one valley is enough</h2>
[[eq:f\left(\tfrac{a+b}2\right)\le\tfrac{f(a)+f(b)}2||Convex: halfway between two points, the ground never lies above the straight connection. Then there is no second valley.]]
[[code:m11_2||A bowl, and a bowl with ripples]]
<p>In the bowl all of a thousand walkers arrive. With ripples it is one in five, with two directions one in thirty, and with five only one in a thousand. The number of valleys grows with every direction.</p>
<h2>What you must believe</h2>
<ul><li><b>The three words are right.</b> A forgotten limit is found by the optimum without mercy.</li><li><b>Halves are allowed.</b> With whole buses or people the corner may lie between two of them, and the problem becomes much harder.</li><li><b>The numbers are known.</b> If prices change, another corner can be the best.</li></ul>
<h2>Exercises</h2>
[[ex:Is x² convex? Is x³?||x² yes. x³ only to the right of 0.]]
[[ex:Costs are 2 for bread and 3 for beans. What does the plan with 4 bread and 3 beans cost?||8 + 9 = 17.]]
[[ex:You have found a plan for 20, and someone proves that no plan costs less than 18. What do you know?||That you are at most 2 above the best.]]''',
discover=r'''
<h2>The question</h2>
<p>How can one prove that nothing cheaper exists, without looking at all plans? Here is a trick. Forget the foods and give a price to each <b>need</b>: so much for a unit of energy, so much for protein, so much for iron.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The rule:</b> the units in a loaf may together not be worth more than the loaf costs. The same holds for the beans.</li><li><b>The consequence:</b> then every plan costs at least as much as the needs are worth. This is a floor for all plans at once.</li><li><b>Guess:</b> how close does the highest floor come to the cheapest plan?</li></ol>
[[eq:b^{\mathsf T}y\ \le\ (Ax)^{\mathsf T}y\ =\ x^{\mathsf T}(A^{\mathsf T}y)\ \le\ c^{\mathsf T}x||What the needs are worth is at most what the plan contains, and this is at most what the plan costs.]]
[[code:m11_3||The proof, in prices]]
<h2>Read the result carefully</h2>
<p>The two meet: floor 16.5, plan 16.5. With this the search is over. You need not trust the computer that found the plan. You only have to check three prices, and you can do that on paper.</p>
<p>The prices also say something. One more unit of iron would cost 1.50, one of protein 0.50. Energy costs nothing, because the plan contains more of it than is needed. Such numbers are called <b>shadow prices</b>. They tell you which limit hurts.</p>
<h2>Try to break it</h2>
<ul><li>Let the beans cost 7. Which corner is the best now, and what are the prices of the needs?</li><li>Demand 19 units of energy instead of 18. Does energy still cost nothing?</li></ul>
<h2>Limits</h2>
<ul><li>That floor and plan meet is true for straight limits and costs. For landscapes with many valleys, a gap usually remains.</li><li>Our kitchen is invented. Stigler himself gave reasons for not recommending his plan to anybody.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down one of your own decisions in the three words. What have you forgotten?</li><li>You have a shopping list for three shops. What is the cheapest order that costs less than an hour?</li><li>Look up a timetable. Which limit hurts most, and what would one more bus be worth?</li></ol>''',
papers=["stigler1945","dantzig1990"],film=F("The cheapest food in the world"),quiz="")
