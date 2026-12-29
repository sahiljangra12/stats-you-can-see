"""The remaining lessons, eighth part: shrinkage, propensity scores, cost of algorithms, calibrated forecasts, search. Same form as lessons10.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts10.py
L["s9"]=dict(
lead="The best answer to each single question need not be the best answer to all of them. Sometimes one is closer to the truth if one is wrong on purpose.",
data=["batters.csv"],
understand=r'''
<h2>Two archers</h2>
<p>The first archer hits nearly the same place every time, a hand’s breadth beside the centre. The arrows of the second lie all around the centre, some of them far out. On average he is exactly right. Whom would you like to have on your team?</p>
<p>There are two ways to miss. One is always wrong <b>in the same direction</b>: this is called <b>bias</b>. Or one <b>scatters</b>: this is called <b>variance</b>. What counts in the end is the distance to the centre, and both add to it. An archer with a small bias and hardly any scatter can be closer than one without any bias.</p>
<h2>Pull towards the middle</h2>
<p>April 1970. Roberto Clemente has got a hit in 18 of his first 45 times at bat: 40%. Will he go on like that? Hardly. Forty-five attempts are few, and whoever is at the top of a list also had luck. So one pulls his number towards the mean of all players. And the number of the last one upwards.</p>
<p>For each single player this looks unfair. For all 18 together, the pulled numbers were <b>three times as good</b> as the measured ones.</p>
[[sim:pull]]
<h2>A price for being bold</h2>
<p>Models are the same. Those that may bend freely follow every accident of their data. So one lets them pay: every large weight costs something. Then the model is only bold where the data really insist. This is called <b>regularization</b>.</p>
<h2>Three things people get wrong</h2>
[[mis:Without bias is best.||Without bias only means: right on average over many repetitions. You have a single one.
A price makes the model worse.||In the old data, always. In new ones often the opposite.
The more data, the more one must pull.||The other way round. With a lot of data, luck is small, and one can let the numbers speak.]]''',
master=r'''
<h2>The error has three parts</h2>
[[eq:E\big[(\hat y-y)^2\big]=\underbrace{(E[\hat y]-f)^2}_{\text{bias}^2}+\underbrace{\operatorname{Var}(\hat y)}_{\text{scatter}}+\underbrace{\sigma^2}_{\text{noise}}||The hat marks the forecast, f is the truth behind the data. The last part nobody can remove.]]
<h2>How far does one pull?</h2>
<p>As far as luck explains the differences. If all players were equally good, their first 45 attempts would still differ by 0.066. One sees 0.070. So most of it is luck, and one keeps only a fifth of each difference.</p>
[[code:s9_1||Eighteen players]]
<p>For 16 of 18 players, the pulled number was closer to the rest of the season. In 1961 Willard James and Charles Stein had proved that this is no accident: as soon as one estimates three or more things at the same time, it is better on average to pull them together. Many statisticians did not believe it at first.</p>
<h2>A price for large weights</h2>
[[eq:\min_w\ \sum_i\big(y_i-x_i^{\top}w\big)^2+\lambda\sum_j w_j^2||Fit the data, but pay lambda for each large weight. This is called ridge regression.]]
[[code:s9_2||Two thousand studies]]
<p>Read the columns from top to bottom. The scatter falls, the bias rises, and their sum has a valley. Without a price the error is 0.110. With the best one it is 0.050, less than half. With too high a price it becomes ten times as large.</p>
<h2>What you must believe</h2>
<ul><li><b>The things belong together.</b> Pulling a baseball player towards the mean of baseball players makes sense, towards the mean of trees it does not.</li><li><b>The columns have the same scale.</b> Otherwise the price depends on whether you measure in metres or in millimetres.</li><li><b>The price was chosen honestly,</b> on data that are not counted afterwards.</li></ul>
<h2>Exercises</h2>
[[ex:Archer A: bias 3, scatter (standard deviation) 1. Archer B: bias 0, scatter 4. Who has the smaller mean squared error?||A: 9 + 1 = 10. B: 0 + 16 = 16.]]
[[ex:The mean of all is 50. One value is 70, and one keeps 40% of each difference. What is the pulled value?||50 + 0.4 · 20 = 58.]]
[[ex:Luck explains a variance of 9, one sees 12. How much of each difference does one keep?||1 − 9/12 = a quarter.]]''',
discover=r'''
<h2>The question</h2>
<p>You have 80 cases and 60 columns. Only four of them matter, and you do not know which. Which kind of price finds them?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>A price on the squares:</b> halving a large weight saves a lot, the last step to zero hardly anything. So all become smaller, and none disappears.</li><li><b>A price on the plain sizes:</b> each step costs the same, also the last. So many weights end at exactly zero. This is called the lasso.</li><li><b>Guess:</b> how many of the 60 columns remain?</li></ol>
[[code:s9_3||Four of sixty]]
<h2>Read the result carefully</h2>
<p>Without a price all 60 columns are used, and the weights are off by 12 in all. With a price on the squares it is 4.8, but there are still 60 columns. With a price on the sizes it is <b>0.8</b>, and 9 columns are left. The four right ones are among them, and five that do not matter.</p>
<p>Look at the last column, too. All four weights are <b>too small</b>. That is the bias that one has paid. So one should not read the numbers as the size of an effect.</p>
<h2>Try to break it</h2>
<ul><li>Let 30 columns matter a little instead of four a lot. Which price is better now?</li><li>Make two columns nearly equal. Which one does the lasso keep, and does it stay with it if you draw the data anew?</li></ul>
<h2>Limits</h2>
<ul><li>We have chosen the price by hand. In practice one takes a cross-validation for it.</li><li>That a column was kept does not mean that it is a cause, nor that a second sample would keep it.</li><li>The calculation with the players treats luck as equally large for all. Efron and Morris did it a little more carefully, and got nearly the same.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a list with few cases in each line (schools, restaurants with three ratings) and pull the values towards the mean. Who falls, who rises?</li><li>Where in your life are you wrong on purpose because it is right on average?</li><li>Take the ratings of a shop. At how many ratings would you begin to believe the 5.0?</li></ol>''',
papers=["efron1975","hoerl1970","tibshirani1996"],film=F("Wrong on purpose"),quiz="")

L["r8"]=dict(
lead="If nobody has drawn lots, one has to look for a stand-in: somebody who was just as likely to be treated, and was not.",
data=["jobs.csv"],
understand=r'''
<h2>Looking for a twin</h2>
<p>A town offers a counsellor to people with debts. After a year, those who had one are worse off than those who had none. So does counselling do harm?</p>
<p>Hardly. Who goes to a counsellor? Somebody who is deep in debt. He would be worse off anyway. One would have to compare him with somebody who has <b>the same debts and the same age</b>, and did not go. With a twin.</p>
<h2>One number instead of a hundred</h2>
<p>With two features one may find twins. With twenty, hardly anybody is like another. But in 1983 Paul Rosenbaum and Donald Rubin showed something surprising. One does not have to compare all the features. A single number is enough: <b>how likely was it that somebody like this would be treated?</b> This is called the <b>propensity score</b>.</p>
<p>If two people had the same chance, say 30%, and one was treated and the other not, then it was, between these two, like a lot.</p>
[[sim:twin]]
<h2>If there is no twin</h2>
<p>Some people are always treated and others never. Nobody can stand in for them. Then no calculation helps. One must say honestly: <b>for these people we do not know</b>.</p>
<h2>Three things people get wrong</h2>
[[mis:After matching, it is as good as an experiment.||Only for what is in the table. A lot also balances what nobody has thought of.
The more columns, the better.||Not what happened after the treatment, and not what only decides about the treatment and has nothing to do with the result.
The score must predict the treatment as well as possible.||If it predicts perfectly, there is nobody left to compare with.]]''',
master=r'''
<h2>The score</h2>
[[eq:e(x)=P(T=1\mid x)||The chance of being treated, for somebody with the features x. Usually calculated with a logistic regression.]]
[[code:r8_1||Counselling]]
<p>As one sees it, the help costs 11 points. Against twins with the same score it brings about 4, and the truth is 5. Always look at the last two lines: <b>are the twins really alike?</b> For the debts the gap was 12, and now it is almost zero. This check needs no result at all. So one can do it before one looks.</p>
<h2>Let the rare ones count more</h2>
<p>Somebody who was treated although hardly anybody like him is treated is valuable: he stands for many. So one lets him count more, by one over his chance.</p>
[[eq:\widehat{\text{ATE}}=\text{mean of }\frac{T_i\,y_i}{e_i}-\text{mean of }\frac{(1-T_i)\,y_i}{1-e_i}||Treated people count one over e, the others one over one minus e.]]
[[code:r8_2||Rare ones, and nobody at all]]
<p>The answer is 6.7 here, and one person alone counts for 155. That is the weakness of this way: a few rare people decide everything. The second table shows the worse case. Below a debt of 8 nobody was helped, above 25 everybody. For these 1,929 people there is <b>no comparison</b>, whatever the program prints.</p>
<h2>What you must believe</h2>
<ul><li><b>Everything that has decided is in the table.</b> The data cannot confirm this.</li><li><b>For each kind of person there are both, treated and not treated.</b></li><li><b>The features were measured before the treatment.</b></li></ul>
<h2>Exercises</h2>
[[ex:Somebody has a chance of 20% and was treated. How much does he count in the weighting?||1 / 0.2 = 5.]]
[[ex:Treated: mean age 52. Others: 44. Twins: 51.5. How much of the difference is gone?||From 8 to 0.5 years, so 94%.]]
[[ex:The scores of the treated lie between 0.6 and 0.95, those of the others between 0.05 and 0.5. What follows?||There is no overlap. The question cannot be answered with these data.]]''',
discover=r'''
<h2>The question</h2>
<p>In the lesson on potential outcomes, we met a job programme of the 1970s for which the lot has given us the answer: about 1,790 dollars. A careful comparison with people from a survey came close. Was that skill or luck? We do the same study nine times, each time with choices that somebody could defend.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Which columns</b> go into the score?</li><li><b>How many twins</b> for each person: one, or five?</li><li><b>How close</b> must they be?</li><li><b>Guess:</b> how far apart will the nine answers lie?</li></ol>
[[code:r8_3||One question, nine answers]]
<h2>Read the result carefully</h2>
<p>The answers lie between <b>−800 and +2,417 dollars</b>. The truth is somewhere in the middle, and not one of the nine hits it. With few columns, many people also have exactly the same score. Then it even matters whom of them the program takes. Here all of them count, each a little.</p>
<p>Would one notice without the lot? The column with the largest imbalance helps. With only age and schooling, one feature still differs by about 1.8 standard deviations, so these three answers can be thrown away. But the other six all look acceptable, and they still lie between 712 and 2,417. This spread is the honest answer. Whoever reports only one of them has hidden the most important thing.</p>
<h2>Try to break it</h2>
<ul><li>Take ten twins, or a limit of 0.01. Does the answer settle?</li><li>Match directly on the six columns, as in the earlier lesson, and not on the score. Is the balance better?</li></ul>
<h2>Limits</h2>
<ul><li>One man may be the twin of several people. This makes the answer less certain than it looks.</li><li>There are 185 people in the programme and 429 in the survey, and the two groups lived in very different circumstances. The better way would be a survey among similar people.</li><li>Gary King and Richard Nielsen have shown that matching on the score alone can even make the balance worse. Look at the balance, not at the method.</li></ul>
<h2>Your own investigation</h2>
<ol><li>“People who read a lot live longer.” Write down what a twin would have to have in common.</li><li>Look for a study that “adjusted for” something. Does it show a table of how alike the groups were afterwards?</li><li>For which decision of your own is there no twin at all?</li></ol>''',
papers=["rosenbaum1983","stuart2010","king2019"],film=F("Looking for a twin"),quiz="")

L["c4"]=dict(
lead="Two programs do the same thing. With a hundred things, both are done at once. With a million, one takes a moment and the other longer than your life.",
data=[],
understand=r'''
<h2>Rice on a chessboard</h2>
<p>There is an old story. A king wants to reward the inventor of chess. He asks for rice: one grain on the first square, two on the second, four on the third, and so on, always twice as many. The king laughs at the modest wish.</p>
<p>The first row is a spoonful. The first half of the board holds a hundred tonnes. For all 64 squares it is 18 billion billion grains, more than the whole world harvests in centuries.</p>
<p>The king had made a mistake that is made in programs, too. He looked at the <b>beginning</b>, and not at <b>how it grows</b>.</p>
<h2>Count the steps</h2>
<p>How long a program takes depends on the computer. How the work <b>grows</b> does not. So one asks: if I have twice as many things, what happens to the number of steps?</p>
<ul><li><b>One more step.</b> Looking up a name in a sorted list: open it in the middle, throw away one half, go on. A million names need 20 looks.</li><li><b>Twice as many.</b> Reading a list from beginning to end.</li><li><b>Four times as many.</b> Comparing each with each.</li><li><b>Squared.</b> Trying all possible selections. Every single further thing doubles the work.</li></ul>
[[sim:growth]]
<h2>Three things people get wrong</h2>
[[mis:Then I will buy a faster computer.||For “all selections”, a computer 1,000 times as fast helps with ten more things.
It was fast in the test.||With how many things? Test with ten times as many, and see what the time does.
The program with fewer lines is the faster one.||One short line can hide a loop through everything.]]''',
master=r'''
<h2>The big O</h2>
[[eq:T(n)=O\big(g(n)\big)\iff T(n)\le c\cdot g(n)\ \text{ for all }n\ge n_0||From some size on, the work grows at most like g, apart from a fixed factor.]]
<p>One leaves out what does not matter when things get large: fixed factors and slower parts. What remains is a <b>class</b> of growth.</p>
[[code:c4_1||From one step to never]]
<p>Look at the lower table. At a billion steps a second, 20 things are easy for almost every method. With 60, “all selections” takes 37 years. With a million, “each with each” takes 17 minutes and good sorting 20 thousandths of a second.</p>
<h2>How the data lie</h2>
<p>The same numbers can lie in a heap, in a sorted row, or in drawers. In the last case the number itself says in which drawer it lies: one calculates the drawer from the number. This is called a <b>hash table</b>. It is behind every dictionary in Python.</p>
[[code:c4_2||Heap, row, drawers]]
<p>In the heap one looks 15,000 times for a number, in the sorted row 14 times, in the drawer once or twice. Sorting the row first costs 260,845 comparisons. That pays off as soon as one searches about 18 times.</p>
<h2>What you must believe</h2>
<ul><li><b>A step is a step.</b> In reality, fetching something from the disk costs a hundred thousand times as much as adding two numbers.</li><li><b>One means the worst case, or the average.</b> Say which one. Quicksort is quick on average and slow on a bad day.</li><li><b>n is large.</b> For small n, the simple way often wins.</li></ul>
<h2>Exercises</h2>
[[ex:A sorted list has a billion names. How many looks does halving need?||30, because 2³⁰ is a little more than a billion.]]
[[ex:“Each with each” takes 2 seconds for 10,000 things. How long for 100,000?||A hundred times as long: 200 seconds.]]
[[ex:3n² + 50n + 1,000 steps. What is the big O?||n². For n = 1,000 the first part is already 98% of it.]]''',
discover=r'''
<h2>The question</h2>
<p>A van has to visit n towns and come back. Which order is the shortest? With 25 towns there are 620,000 billion billion ways. At a billion ways a second this takes 20 million years. Can one do better?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Try all:</b> certainly right.</li><li><b>Remember:</b> for each set of towns and each last town, only the shortest way so far matters. All others can be forgotten.</li><li><b>Be content:</b> always go to the nearest town, then turn pieces round as long as it helps.</li><li><b>Guess:</b> how much longer is the round trip of the third way?</li></ol>
[[code:c4_3||A round trip]]
<h2>Read the result carefully</h2>
<p>With 12 towns, remembering needs 56,331 steps instead of 39,916,800 ways, and the answer is the same. It still doubles with each further town, but that is far better than what it was before: 25 towns need 20 billion steps, that is less than a minute instead of 20 million years.</p>
<p>The third way was perfect in all three cases, and needs hardly any time. But it <b>promises nothing</b>. With more towns it is often a few per cent too long. For a van that is good enough. This is the real choice: certainly the best and slow, or probably good and quick.</p>
<p>For this problem nobody knows a method that is always right and whose work grows only like a fixed power of n. Whether there can be one is an open question of mathematics, with a prize of a million dollars on it.</p>
<h2>Try to break it</h2>
<ul><li>Search for a map on which “nearest and repair” is wrong. How many random maps do you need?</li><li>How many towns does “remember” manage on your computer before the memory is full?</li></ul>
<h2>Limits</h2>
<ul><li>We count steps in Python, which are slow ones. The number stays right, the seconds do not.</li><li>Real roads are not straight, and the way there can be longer than the way back.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Time a program of yours with 1,000, 2,000 and 4,000 things. Does the time double, or does it quadruple?</li><li>How do you look for a book at home? Which class of growth is that?</li><li>Look for a loop inside a loop in an old program. Would a dictionary help?</li></ol>''',
papers=["knuth1976","hoare1962","bellman1962"],film=F("Rice on a chessboard"),quiz="")

L["d10"]=dict(
lead="“It will rain with 70%.” On the next day the sun shines. Was the forecast wrong? One day cannot tell. A hundred can.",
data=["diamonds.csv"],
understand=r'''
<h2>Seventy per cent</h2>
<p>You hear “70% rain”, you take the umbrella, and the sun shines all day. Was the forecast bad?</p>
<p>Not at all. If it always rained after “70%”, the forecaster would be too careful. She should be wrong on three of ten such days. You can only judge her by <b>many</b> days: collect all of those on which she said 70%, and count how often it rained. If it was about 70 of 100, you can rely on her numbers. Then one calls her <b>calibrated</b>.</p>
<h2>Being right is not enough</h2>
<p>Two forecasters know the weather equally well. On every day both agree about whether rain is more likely than not. But one of them exaggerates: instead of 70% he says 90%, instead of 30% he says 10%. Asked only for yes or no, both are right equally often. Nevertheless the second is dangerous. He says 5%, you leave the umbrella at home, and on every fifth of these days you get wet.</p>
[[sim:umbrella]]
<h2>What does one need the number for?</h2>
<p>For decisions. If an umbrella is a small nuisance and getting wet a large one, take it from 20% on. If you wash your hair anyway, perhaps only from 80%. This only works if 20% <b>really means</b> 20%. Many modern computer programs are like the second forecaster: often right, and much too sure of it.</p>
<h2>Three things people get wrong</h2>
[[mis:It said 10% and it happened, so the model is broken.||Every tenth time it must happen.
A model that is right in 95% is 95% sure in each case.||In some cases it knows, in others it guesses. The mean does not tell you which is which.
Calibrated means good.||Somebody who always says “39%”, because it rains on 39% of the days, is calibrated. He just knows nothing.]]''',
master=r'''
<h2>A mark for percentages</h2>
[[eq:\text{Brier}=\frac1n\sum_i(p_i-y_i)^2||p is what was said, y is 1 if it happened and 0 if not. Zero is perfect.]]
[[code:d10_1||The honest one and the loud one]]
<p>Both are right on 72.0% of the days. But look at the first line on the right: he said 5%, and it rained on 19% of these days. The mark notices it, 0.205 against 0.184. Whoever always says 39% gets 0.239.</p>
<p>One cannot trick this mark. On average it is best if one says what one really believes.</p>
<h2>Repair</h2>
<p>The loud one is not stupid. The <b>order</b> of his days is right, only the scale is not. So one learns, from days that have passed, a single number by which one divides his log odds.</p>
[[code:d10_2||One number is enough]]
<p>The number is 2.59, and he had exaggerated 2.5 times. Afterwards his mark is as good as that of the honest one, and the costs fall from 0.98 to 0.90 umbrellas a day. Large neural networks are repaired in exactly this way.</p>
<h2>What you must believe</h2>
<ul><li><b>The days for the repair are like the later ones.</b></li><li><b>There are enough of them.</b> With 20 days one cannot tell 70% from 80%.</li><li><b>Calibrated on the whole is not calibrated for everyone.</b> Check it for groups, too: summer and winter, old and young.</li></ul>
<h2>Exercises</h2>
[[ex:Four forecasts: 90%, 80%, 20%, 10%. It rained on the first and the third day. How large is the Brier score?||(0.01 + 0.64 + 0.64 + 0.01) / 4 = 0.325.]]
[[ex:Of 200 cases with “60%”, 90 came true. By how much is the model off?||45% instead of 60%: 15 points too high.]]
[[ex:An umbrella costs 1, getting wet 8. From which chance of rain on do you take it?||From 1/8 = 12.5% on.]]''',
discover=r'''
<h2>The question</h2>
<p>A model guesses the price of a diamond: 4,000 dollars. How far off may it be? One would like a range with a promise: <b>in nine of ten cases the true price lies inside</b>. Without having to believe in a bell curve, or even in the model.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Learn</b> with 2,000 diamonds.</li><li><b>Measure the mistakes</b> on 1,000 others, sort them, and take the one below which 90% lie. This is the width.</li><li><b>Try it out</b> on 2,988 new ones.</li><li><b>Guess:</b> is the promise also kept for the large stones?</li></ol>
[[code:d10_3||A range with a promise]]
<h2>Read the result carefully</h2>
<p>The promise is kept: 90% of the new diamonds lie inside. That is no luck. As long as the new cases come from the same source as the old ones, it can be <b>proved</b>, for any model, even a bad one. A bad model only gets wider ranges.</p>
<p>But now look at the groups. With one width for all, the range holds for 100% of the small stones, and for only <b>60%</b> of the large ones. The promise was made for the mean, and the mean hides that the small ones pay for the large ones. If one measures the mistakes as a share of the price, it becomes much fairer: 93, 91 and 88%.</p>
<h2>Try to break it</h2>
<ul><li>Let the new diamonds only be large ones. What becomes of the promise?</li><li>Replace the model by “always 4,000 dollars”. Is the promise still kept? How wide is the range?</li></ul>
<h2>Limits</h2>
<ul><li>Our model only knows the weight. Cut and colour would make the range narrower.</li><li>The promise holds before you see the diamond. For this one stone in your hand it says less.</li><li>We have looked at three groups. With enough groups, one of them will always look bad by chance.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down a percentage for 20 small things in the coming week. Which of them came true? Are you too sure?</li><li>Look up the chance of rain every evening for two weeks and mark the days on which it rained.</li><li>Where do you hear a number without any range? What would you have to know to add one?</li></ol>''',
papers=["brier1950","guo2017","angelopoulos2023"],film=F("Seventy per cent"),quiz="")

L["a1"]=dict(
lead="Before machines learned from examples, they were taught to think ahead: to go through what is possible, and to leave out what is not worth it.",
data=[],
understand=r'''
<h2>The puzzle that cannot be solved</h2>
<p>Eight tiles in a frame with nine places. One place is free, so one can push. The numbers are to stand in order. In 1880, people all over America sat over a larger brother of this puzzle, with fifteen tiles. In the most famous task only the last two tiles were exchanged. Everybody was close. <b>Nobody managed it.</b></p>
<p>It is impossible. Of all the ways to put the tiles into the frame, just <b>one half</b> can be reached by pushing. The other half is another world, and no way leads across.</p>
<h2>A map of all possibilities</h2>
<p>How does one know this? One thinks of each arrangement as a <b>place</b>, and of each push as a <b>path</b> between two places. Then solving means finding the way on a map. For eight tiles this map has 181,440 places. A computer can visit all of them in a second.</p>
<p>In the 1950s this was the first idea of an artificial intelligence: <b>thinking is searching</b>. Chess, proofs, plans, everything can be drawn as such a map.</p>
[[sim:puzzle]]
<h2>The trouble with the maps</h2>
<p>They grow terribly. For fifteen tiles there are ten million million places, for chess a number with 45 digits. One cannot visit them all. So one needs a <b>hunch</b>: which way looks promising? A good hunch makes the difference between a second and never.</p>
<h2>Three things people get wrong</h2>
[[mis:The computer tries everything.||Only for tiny problems. Otherwise the skill lies in what it does not try.
A hunch makes the answer uncertain.||Not if it never promises too much. Then the first solution found is certainly a shortest one.
That is not real AI.||Every route planner, every timetable and every chess program works like this to this day, now often together with learned hunches.]]''',
master=r'''
<h2>First near, then far</h2>
<p>Start at the goal, look at everything that is one push away, then two, then three. So one finds the shortest way to every place.</p>
[[code:a1_1||The whole map]]
<p>No position is more than 31 pushes away. And the one with the 7 and the 8 exchanged does not appear at all. The computer has not given up. It has visited everything that can be reached.</p>
<h2>Moves so far, plus moves still to come</h2>
[[eq:f(s)=g(s)+h(s)||g: moves made so far. h: a guess of how many are still needed. Always continue where the sum is smallest.]]
<p>As a guess we take: how far is each tile from its place, if no other one were in the way? They are always in the way, so in truth it takes at least as long. This is the condition: <b>h never promises too much</b>. Then the first solution is a shortest one. The method was published in 1968 and is called A*, spoken “A star”.</p>
[[code:a1_2||Blind, wise, greedy]]
<p>For a hard position, the blind search looks at 181,439 places, and A* at a few thousand. Both find the shortest way. The greedy one only listens to its guess. It looks at 76 places and needs 57 moves instead of 31. All three have their use.</p>
<h2>What you must believe</h2>
<ul><li><b>The world stands still while one thinks,</b> and one knows exactly what every move does.</li><li><b>One can recognise the goal.</b></li><li><b>The guess is quick to calculate.</b> A perfect one that takes an hour helps nobody.</li></ul>
<h2>Exercises</h2>
[[ex:At each step there are 3 possibilities, and the goal is 10 steps away. How many ways are there at most?||3¹⁰ = 59,049.]]
[[ex:g = 6, h = 4 here and g = 3, h = 8 there. Where does A* continue?||At the first one: 10 is less than 11.]]
[[ex:May one use “number of tiles in the wrong place” as h?||Yes. Each of them must move at least once. But it promises less than the distances, so one has to look at more.]]''',
discover=r'''
<h2>The question</h2>
<p>There is a second kind of thinking without learning: to <b>conclude</b>. From facts and rules follow new facts. And in a game there is an opponent who thinks as well. Can a machine do both, and say <b>why</b>?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Rules:</b> as long as one of them fits, add what follows from it.</li><li><b>Noughts and crosses:</b> think each game through to the end. X takes the best for X, O the best for O.</li><li><b>Guess:</b> who wins if both play perfectly?</li></ol>
[[code:a1_3||Concluding, and playing]]
<h2>Read the result carefully</h2>
<p>The program knows that the animal is a penguin, and it can give the reason for each step. This is what learned systems often cannot do. But it only knows what somebody has written down. A penguin in a zoo in Oslo is beyond it.</p>
<p>In the game there are 5,478 positions, and perfect play ends in a <b>draw</b>. After one careless answer, however, X wins for certain. In 2007 a group around Jonathan Schaeffer had calculated checkers through to the end: 500 billion billion positions, eighteen years of work, the same result. A draw. For chess, nobody knows it.</p>
<h2>Can this be called thinking?</h2>
<p>Alan Turing found the question too vague in 1950 and proposed another one: can one tell the machine from a human by its answers? This is not an answer to the old question, but it is one that can be examined. Decide for yourself after you have seen the program at work: does it think, or does it only search? And how would you notice the difference in a human?</p>
<h2>Try to break it</h2>
<ul><li>Add the rule “is a bird → can fly”. What does the program conclude about the penguin?</li><li>Let O answer in the middle instead of beside the corner. Does X still win?</li></ul>
<h2>Limits</h2>
<ul><li>Our rules know neither “usually” nor “perhaps”.</li><li>Real problems seldom have a clear goal and fixed moves.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Draw the map for a small puzzle: a wolf, a goat and a cabbage have to cross a river. How many places does it have, and which are forbidden?</li><li>Write down five rules by which you decide what to wear. When do they contradict each other?</li><li>What hunch do you use when you look for your keys? Does it ever promise too much?</li></ol>''',
papers=["hart1968","turing1950","schaeffer2007"],film=F("The puzzle that cannot be solved"),quiz="")
