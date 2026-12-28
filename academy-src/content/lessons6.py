"""The remaining lessons, third part: random variables, many variables, science, doubt, projects. Same form as lessons5.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts5.py
L["s3"]=dict(
lead="Nobody knows what the next throw will be. And still, one can say with great confidence what ten thousand throws will look like. Chance has shapes, and each shape tells how it was made.",
data=[],
understand=r'''
<h2>A number that is not there yet</h2>
<p>Before you throw two dice, the sum is not a number. It is a list of possibilities, and each has its chance: 7 comes most often, 2 and 12 hardly ever. Such a thing is called a <b>random variable</b>. The list of its chances is its <b>distribution</b>. You cannot know the next value. But you can know the whole shape.</p>
<h2>Four machines</h2>
<p>Why do so many different things have the same few shapes? Because the shape does not come from the thing. It comes from the way in which chance has worked. Four ways are enough for most of the world:</p>
<ul><li><b>Adding.</b> Many small pushes, some up, some down. They make the <b>bell curve</b>. Errors of measurement are like that.</li><li><b>Multiplying.</b> Each step makes it larger or smaller by some percent. Most results stay small, and a few become gigantic. Incomes and the sizes of cities look like this.</li><li><b>Counting.</b> Many chances, each of them rare: accidents, printing errors, calls in a minute.</li><li><b>Waiting.</b> How long until it happens for the first time?</li></ul>
[[sim:machines]]
<h2>The middle and the spread</h2>
<p>If you repeat it endlessly, the mean settles at one number, the <b>expected value</b>. The <b>variance</b> says how far the values scatter around it. If you add two things that do not know each other, their variances add up as well. If they move together, that is no longer true, and the <b>covariance</b> says by how much.</p>
<h2>Three things people get wrong</h2>
[[mis:The expected value is the value that one expects.||For a die it is 3.5, and no die has ever shown 3.5. It is the mean of endless repetition.
Everything in nature follows the bell curve.||Only what is added up from many small parts. What grows by percentages does not.
Four accidents in one place cannot be chance.||In a long enough list, chance itself makes such places. First calculate how many to expect.]]''',
master=r'''
<h2>Expected value and variance</h2>
[[eq:E(X)=\sum_x x\,P(X=x)||Each value, times its chance, and all added up.]]
[[eq:\operatorname{Var}(X)=E\big[(X-E(X))^2\big]||The average of the squared distance from the expected value. Its root is the standard deviation.]]
[[code:s3_1||Two dice, and one die counted twice]]
<p>Two dice, and one die doubled: both have the mean 7. But the variance is 5.8 for the first and 11.7 for the second. Two dice can balance each other. A doubled die cannot.</p>
[[eq:\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)||Variances add up, plus twice the part that the two have in common.]]
<h2>Each machine has its shape</h2>
[[table:Four ways of chance||How it is made|Name|Mean|Variance||add many small parts|normal|μ|σ²||multiply many factors|lognormal|above the median|very large||count rare events|Poisson|λ|λ||wait for the first one|exponential|1/λ|1/λ²]]
[[code:s3_2||Four machines and their results]]
<p>Look at the last column. With multiplying, the largest of 100,000 results is more than 200 times the median. And then see what the logarithm does: it turns multiplying into adding, and the bell is back.</p>
<h2>What you must believe</h2>
<ul><li><b>The parts do not know each other.</b> If all pushes come from the same storm, there is no bell.</li><li><b>No part is larger than all the others together.</b></li><li><b>For counting: the rate is the same everywhere.</b> If some places are more dangerous, the variance grows above the mean. That is the test.</li></ul>
<h2>Exercises</h2>
[[ex:A lottery ticket wins 100 with a chance of 1%, and otherwise nothing. Expected value and variance?||1, and (100² · 0.01) − 1² = 99.]]
[[ex:A page has 0.5 printing errors on average. How often is a page free of errors?||With counting of rare events: e to the −0.5 = 61%.]]
[[ex:X has the variance 4 and Y the variance 9, and they are independent. What is the standard deviation of X − Y?||Variances add up, also for a difference: 13, and its root is 3.6.]]''',
discover=r'''
<h2>The question</h2>
<p>In 1898 the statistician Ladislaus von Bortkiewicz published a strange table. For 20 years, the Prussian army had recorded how many soldiers in each corps were killed by the kick of a horse. In most years there was none in a corps. Once there were four. Was this corps careless?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Which machine?</b> Many soldiers, many horses, and for each a tiny chance. So: counting.</li><li><b>What does it predict?</b> With 122 deaths in 200 corps-years the mean is 0.61. Everything else follows from this single number.</li><li><b>What would speak against it?</b> A variance clearly above the mean.</li></ol>
[[code:s3_3||Horse kicks in the Prussian army]]
<h2>Read the result carefully</h2>
<p>Expected 108.7 years without a death, and there were 109. Expected 66.3 with one, and there were 65. The mean is 0.61 and the variance is 0.611. And the corps with four? In a list of 200, chance alone produces such a year about every second time. There is nothing to explain.</p>
<p>The last line shows what we would have seen otherwise. If two of the ten corps had been five times as dangerous, the variance would be about 0.90.</p>
<h2>Try to break it</h2>
<ul><li>Make the two dangerous corps only twice as dangerous. Would you still notice it in 200 corps-years?</li><li>Join the ten corps into five pairs. What happens to mean and variance?</li></ul>
<h2>Limits</h2>
<ul><li>This is the table that all textbooks print. Bortkiewicz had 14 corps. Four of them were built differently, and he looked at the ten others separately.</li><li>That a shape fits does not prove how it was made. Different machines can produce shapes that look alike.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Count something rare for 30 days: calls from unknown numbers, buses that do not come. Compare mean and variance.</li><li>Collect 50 prices in a shop. Draw them, then draw their logarithms. Which is closer to a bell?</li><li>Find a news story about a “cluster”. How many places were looked at in order to find it?</li></ol>''',
papers=["limpert2001","lyon2014"],film=F("The shape of chance"),quiz="")

L["m9"]=dict(
lead="You stand on a mountain in thick fog and want to go down. You see nothing. But you feel the slope under your feet. This is enough for you, and it is enough for a machine with a million directions.",
data=["gapminder.csv"],
understand=r'''
<h2>One direction after the other</h2>
<p>The height of a landscape depends on two numbers: how far east, and how far north. How steep is it here? That is no longer a single question. So ask twice. First take a small step to the east and see how the height changes. Then go back, and take a small step to the north.</p>
<p>These two answers are called <b>partial derivatives</b>. Write them side by side, and you have an arrow. It is called the <b>gradient</b>.</p>
<h2>The arrow knows everything</h2>
<p>Something surprising follows. The arrow points in the direction in which it goes up most steeply. If you turn round, you look down the steepest way. And across the arrow, there is no slope at all: this is the path that goes neither up nor down.</p>
[[sim:downhill]]
<h2>Down in the fog</h2>
<p>So there is a recipe. Feel the slope. Take a step against the arrow. Feel again. This is called <b>gradient descent</b>. It needs no map, and it does not matter whether there are two directions or a million. For each direction there is one more number in the arrow, and nothing else changes.</p>
<p>In a machine that learns, the height is its error, and the directions are its settings. Learning means going downhill.</p>
<h2>Three things people get wrong</h2>
[[mis:Larger steps arrive sooner.||Up to a point. Beyond it you jump over the valley, and land higher than before.
The steepest way down is the shortest way to the bottom.||Not in a narrow valley. There it runs from one slope to the other.
Where the ground is level, you are at the bottom.||It can be a peak, a pass between two mountains, or a small hollow far above the sea.]]''',
master=r'''
<h2>Partial derivatives and the gradient</h2>
[[eq:\frac{\partial f}{\partial x}=\lim_{h\to0}\frac{f(x+h,\,y)-f(x,y)}{h}||Change only x and hold y still. Then it is ordinary calculus.]]
[[eq:\nabla f=\left(\frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y}\right)||All slopes side by side: one number for each direction.]]
<p>Take $f=x^2+3y^2+xy$. If y stands still, it is a number like any other: $\partial f/\partial x=2x+y$. In the same way $\partial f/\partial y=6y+x$. At the place (2, 1) the gradient is (5, 8).</p>
<h2>The slope in every other direction</h2>
[[eq:\text{slope in the direction }u=\nabla f\cdot u=|\nabla f|\cos\alpha||The dot product of the arrow and the direction. It is largest if both point the same way, and zero if they stand at a right angle.]]
[[code:m9_1||Feel the slope in eight directions]]
<h2>Going down</h2>
[[eq:p_{\text{new}}=p-\eta\,\nabla f(p)||A step against the arrow. η is the step size: small steps are safe and slow, large ones are fast until they fail.]]
[[code:m9_2||Four step sizes, and a million directions]]
<p>With 0.30 it arrives. With 0.33 it is thrown out, further with every step. Between them lies a border: 2 divided by the strongest curvature. Here that curvature is 6.24, and the border is 0.32.</p>
<h2>A chain of many</h2>
<p>If f depends on something that depends on x and y, the slopes multiply along every path, and the paths are added up. This is the chain rule for many variables. In a neural network one runs through the chain from the end to the beginning, and gets all slopes in a single pass. It is called backpropagation.</p>
<h2>What you must believe</h2>
<ul><li><b>The landscape is smooth.</b> At an edge the arrow says little about the other side.</li><li><b>The step fits the curvature.</b> The border is given by the narrowest valley.</li><li><b>One hollow only.</b> With several, the result depends on where you began.</li></ul>
<h2>Exercises</h2>
[[ex:Find the gradient of f = x²y at (3, 2).||(2xy, x²) = (12, 9).]]
[[ex:The gradient is (3, 4). How steep is the steepest way up, and in which direction is it level?||√(9 + 16) = 5. Level at a right angle to it, for example (4, −3).]]
[[ex:f = x², the start is at 1, the step size is 0.5. Where are you after one step? And with the step size 1?||1 − 0.5 · 2 = 0, right at the bottom. With 1 you land at −1, then at 1 again, for ever.]]''',
discover=r'''
<h2>The question</h2>
<p>Income and life expectancy in 142 countries, in the year 2007. Which line fits best? There is a formula for it. But let us find it by going downhill: the two directions are the height and the slope of the line, and the altitude is the error.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is the altitude?</b> The mean of the squared distances between the line and the countries.</li><li><b>Where do we begin?</b> With the line zero, which is certainly wrong.</li><li><b>Guess:</b> does it matter whether income is written in dollars or as a logarithm?</li></ol>
[[code:m9_3||A line that rolls downhill]]
<h2>Read the result carefully</h2>
<p>With income in dollars and an ordinary step size, the error grows without end. So make the step a hundred million times smaller. Now nothing explodes. But after 10,000 steps the error is still 2,016.</p>
<p>The reason is the landscape. A change of the slope by 1 moves the forecast by thousands of years, and a change of the height by 1 moves it by one year. The valley is extremely long and extremely narrow. The step that is safe across is almost nothing along.</p>
<p>After taking the logarithm, centring and scaling, the valley is round. A hundred steps are enough, and the result agrees with the exact formula: where income is ten times as high, people live 16.6 years longer on average. That is a description and not proof of a cause.</p>
<h2>Try to break it</h2>
<ul><li>Take the logarithm, but do not centre. How many steps do you need now?</li><li>Raise the step size for the scaled version. From which value on does it fail?</li></ul>
<h2>Limits</h2>
<ul><li>For a line, the exact formula is better. The descent pays off when there is no formula, or when there are too many directions.</li><li>Real networks use only a few examples for each step. The arrow then trembles.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a map with contour lines. Draw the way of the water from a peak. At which angle does it cross the lines?</li><li>Bring a shower to the right temperature, and watch your own step size. When do you overshoot?</li><li>In the experiment, find a start from which the walker ends in the wrong hollow. How could he notice?</li></ol>''',
papers=["rumelhart1986","li2018"],film=F("Down in the fog"),quiz="")

L["r1"]=dict(
lead="Science is not a collection of things that are true. It is a way of asking so that the world can say no. And because life is short, it is also the art of choosing the question.",
data=[],
understand=r'''
<h2>Two doors in Vienna</h2>
<p>In the 1840s a hospital in Vienna had two clinics for giving birth. Women were sent to one or the other by the day on which they came, in turn. In the first, between 1841 and 1846, one mother in ten died of a fever. In the second it was one in 26. The same house, the same city, the same years.</p>
<p>Everybody had an explanation. Bad air. Too many patients. Fear. A young doctor, Ignaz Semmelweis, did something else. He asked of every explanation: what would we have to see if it were true?</p>
<ul><li><b>Bad air</b> hangs over the whole city. Then both clinics should suffer alike. They did not.</li><li><b>Too many patients?</b> Then full years should be bad years. They were not.</li><li><b>Something on the hands?</b> In the first clinic the students came straight from examining the dead. In the second the midwives did not. Then washing must help.</li></ul>
<p>From May 1847, everybody had to wash their hands in chlorinated lime. In 1848, one mother in 79 died in the first clinic. It was no longer the worse door.</p>
<h2>What makes a question scientific</h2>
<p>Not the subject, and not the white coat. It is that an answer could turn out to be <b>wrong</b>, that one says beforehand what would count as wrong, and that others can look too.</p>
<h2>And which question is worth it?</h2>
<p>There are more good questions than years. Two things count: how much would the answer change, and can you find it with what you have? The easiest problems are often easy because nobody needs them. The greatest are often great because nobody can solve them.</p>
[[sim:problems]]
<h2>Three things people get wrong</h2>
[[mis:Science proves things.||It throws out what does not survive. What is left is trusted as far as it has been tested.
First collect data, then see what comes out.||Without a question you do not know which data you need, or what is missing.
Whoever is right will be believed.||Semmelweis was right about the hands, and most of his colleagues did not follow him. An explanation must also be shown to others so that they can check it.]]''',
master=r'''
<h2>The logic of the test</h2>
[[eq:(H\Rightarrow P)\ \text{ and }\ \lnot P\ \ \Rightarrow\ \ \lnot H||If the explanation demands a result, and the result does not come, then the explanation cannot be right as it stands.]]
<p>The reverse does not hold. If P does come, H has survived, together with all other explanations that also demand P. So the best test is one in which two explanations demand <b>different</b> things.</p>
[[code:r1_1||Two clinics, six years]]
<h2>Three explanations and what they demand</h2>
[[code:r1_2||Ask every explanation for its prediction]]
<p>Why is this comparison so strong? Because the day of arrival decided who came to which door, and not the health of the woman. It is almost a drawing of lots, made by an accident of the timetable.</p>
<h2>A blemish that one must not hide</h2>
<p>When researchers looked at the monthly figures again in 2022, they found something uncomfortable. In the five months <b>before</b> the washing began, the rate in the first clinic had already fallen, from about 11% to 5%. That was before his rule, so it cannot be the work of the rule. A before-and-after comparison is only as good as the calm before it. What carries the case is the second clinic beside it, and that the rate stayed low.</p>
<h2>Choosing a problem</h2>
[[eq:\text{worth}\approx P(\text{solved})\times\text{gain if solved}||Chance times importance. Both are guesses, and guessing them is a skill that one can train.]]
[[code:r1_3||A career of choices, simulated]]
<p>The numbers of this game are invented. Its lesson is not: whoever looks only at the importance does well, whoever looks only at the ease does badly, and whoever multiplies does best. And one more thing: looking twice as long before the choice brings more than any other rule. The biologist Uri Alon gives new members of his laboratory three months before they may commit to a problem.</p>
<h2>What you must believe</h2>
<ul><li><b>Nothing else changed.</b> If other things were altered along with the washing, one cannot tell them apart.</li><li><b>One counts in the same way</b> before and after, here and there.</li><li><b>The failures are told too.</b> An explanation that was adapted to every result has predicted nothing.</li></ul>
<h2>Exercises</h2>
[[ex:“My plants grow better with music.” Which result would refute it?||Two equal groups, by lot, one with music. After a fixed time the one with music has not grown more, by a measure that was chosen before.]]
[[ex:Explanation A demands a rise. Explanation B demands no change. You see a fall. What follows?||Both are refuted as they stand. A third one is needed.]]
[[ex:Problem 1: gain 100, chance 5%. Problem 2: gain 20, chance 40%. Which?||5 against 8. The second, unless you learn so much on the way to the first that it counts as well.]]''',
discover=r'''
<h2>The question</h2>
<p>How many mothers would have lived if the first clinic had been like the second? And how sure is it that the washing helped, and not chance?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What do we compare?</b> The years 1841 to 1846, before the washing, clinic against clinic. Then 1846 against 1848 in the first clinic. The year 1847 is left out, because the change fell in the middle of it.</li><li><b>What is the unit?</b> A birth.</li><li><b>What would speak against it?</b> The second clinic falling just as much at the same time.</li></ol>
<p>The first program above gives the answer to the first question. In six years 1,989 mothers died in the first clinic. With the rate of the second it would have been 778. The difference is more than 1,200 lives behind one of two doors.</p>
<p>The second gives the answer to the other. From 11.4% to 1.3%: the difference is about 10 points, and the interval from 9.1 to 11.2 leaves no room for chance. In the second clinic the rate fell too, from 2.8% to 1.3%, but by far less.</p>
<h2>Try to break it</h2>
<ul><li>Change <code>before</code> to 1845, a better year: 3,492 births and 241 deaths. Does the result survive?</li><li>In the third program, make importance and chance opposite: the greater the gain, the smaller the chance. Which rule wins now?</li></ul>
<h2>Limits</h2>
<ul><li>Semmelweis collected and published the figures himself, and the reasons why women moved between the clinics are only partly known.</li><li>He did not know bacteria. His explanation was right about the hands and incomplete about the rest.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take an explanation that you like, and write down one result that you would accept as its end.</li><li>Write a list of ten questions that you could work on. Give each a number for importance and one for chance. Sleep on it, and do it again.</li><li>Ask someone who does research: how did you come to your question? How much of it was chosen?</li></ol>''',
papers=["loudon2013","stang2022","platt1964","alon2009"],film=F("Two doors"),quiz="")

L["t2"]=dict(
lead="Whoever believes everything is easily deceived. Whoever doubts everything learns nothing. In between lies a craft: doubting as much as the claim deserves, and yourself first.",
data=["countries_2022.csv"],
understand=r'''
<h2>Dirty pages</h2>
<p>Before there were calculators, people used thick books full of logarithms. In 1881 the astronomer Simon Newcomb noticed something that everybody could have seen: the first pages were far more worn than the last. So people looked up numbers beginning with 1 more often than numbers beginning with 9.</p>
<p>Most of us would have shrugged. Newcomb asked why. The answer is a law for the numbers of this world: about 30% begin with a 1, and fewer than 5% begin with a 9. Today it helps to find invented figures, because whoever invents numbers does not know it.</p>
[[sim:firstdigit]]
<h2>Doubt is a dose</h2>
<p>“My neighbour has a dog.” You believe it at once, and you are right to do so. “A stone floated in the air yesterday.” Now you want to see more than one witness. That is not unfair. The stranger the claim, the stronger the evidence must be. And the evidence is on the side of the one who claims.</p>
<h2>Four questions</h2>
<ul><li><b>How do they know?</b> Seen, measured, calculated, or heard?</li><li><b>What else could explain it?</b></li><li><b>Compared with what?</b></li><li><b>What would they accept as a sign that they are wrong?</b></li></ul>
<h2>Three things people get wrong</h2>
[[mis:A sceptic says no.||A sceptic says: show me. And if it is shown, he says yes.
He is paid for it, so it is false.||That is a reason to look more closely. It is not an answer. What counts is whether the argument holds.
There are two sides, so the truth lies in the middle.||If one says 2 + 2 = 4 and the other says 6, it is not 5.]]''',
master=r'''
<h2>How strong must the evidence be?</h2>
[[eq:\text{odds after}=\text{strength of the evidence}\times\text{odds before}||The same evidence moves everybody by the same factor. Where you arrive depends on where you stood.]]
[[code:t2_1||The same evidence for three claims]]
<p>Evidence that fits 20 times better makes the dog certain and the drug probable. For the floating stone, almost nothing changes. To believe it, you would need evidence that is about 19 million times more likely if it is true.</p>
<h2>Two ways to be wrong</h2>
[[code:t2_2||Believe all, believe nothing, or check]]
<p>Who believes everything takes in 700 false things. Who believes nothing misses 300 true ones. Both have saved themselves the work of checking.</p>
<p>The second part of the program turns the doubt against yourself. If you say “90% sure” and are right in 60% of the cases, your word is worth less than you think. If “90%” means 90%, you are <b>calibrated</b>. It can be learned, by writing it down and counting.</p>
[[eq:\text{Brier score}=\frac1n\sum(p_i-y_i)^2||The mean squared distance between how sure you were and what happened: 1 if it was so, 0 if not. Small is good.]]
<h2>Broken arguments</h2>
[[table:Seven that you will meet this week||Name|How it goes|What is missing||against the person|“What does he know, he is no doctor.”|whether he is right||straw man|“So you want to forbid all cars?”|what was really said||false choice|“Either this plan or ruin.”|all other plans||after, therefore because|“I took the pill, then I felt better.”|what happens without the pill||authority|“A Nobel laureate says so.”|the reasons, and whether it is his field||circle|“It is true, because it says so itself.”|a reason from outside||the crowd|“Millions cannot be wrong.”|a look at history]]
<p>One warning. A bad argument for a claim does not make the claim false. It only means that this reason does not count.</p>
<h2>What you must believe</h2>
<ul><li><b>Your starting point is honest.</b> If you call everything you dislike improbable, you will need endless evidence for it.</li><li><b>The same measure for both sides.</b> Ask as sharply when you like the result.</li></ul>
<h2>Exercises</h2>
[[ex:You give a claim 10%. The evidence fits 9 times better if it is true. Where are you now?||1 to 9, times 9, is 1 to 1: 50%.]]
[[ex:“Since we got the new logo, sales have risen by 8%.” Name the broken argument and the missing comparison.||After, therefore because. How did sales develop before, and with competitors that have the old logo?]]
[[ex:You said 80% five times, and were right four times. What is your Brier score?||(4 · 0.2² + 1 · 0.8²) / 5 = (0.16 + 0.64) / 5 = 0.16. You are calibrated.]]''',
discover=r'''
<h2>The question</h2>
<p>Does Newcomb’s observation hold for something that has nothing to do with books? We take the number of people in 218 countries and areas. And could one tell invented figures from real ones?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What does the law say?</b> The digit d comes first with the chance log₁₀(1 + 1/d).</li><li><b>What is far?</b> We calculate a distance between the table and the law, and let 5,000 honest tables show how far chance goes.</li><li><b>Guess:</b> how many of the 218 begin with a 1?</li></ol>
[[code:t2_3||With which digit do numbers begin?]]
<h2>Read the result carefully</h2>
<p>68 populations begin with a 1. The law says 66. The distance is 5.6, and honest tables stay below 15.6 in 95 of 100 cases. The invented numbers lie at 97.5 and are caught at once.</p>
<p>And now the last line. The heights of 218 people, honestly measured, have a distance of 506. All of them begin with a 1! Nobody has cheated. The law only holds for numbers that reach over several powers of ten. An alarm is therefore a reason to look, and never a proof of fraud.</p>
<h2>Try to break it</h2>
<ul><li>Multiply all populations by 3.7, as if they were counted in another unit. Does the law still hold? Why must it?</li><li>Invent 218 numbers by hand, or ask friends to. How far are you from the law?</li></ul>
<h2>Limits</h2>
<ul><li>A forger who knows the law can keep to it. The experiment above shows how.</li><li>In our program, invented means equal chances for all numbers of seven digits. People invent numbers in other ways.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down 20 forecasts for the coming week, each with a percentage. At the end calculate your Brier score.</li><li>Take a claim that you <b>like</b>, and look for the best argument against it for ten minutes.</li><li>Collect the first digits of 100 numbers from one newspaper. Leave out dates, and say why.</li></ol>''',
papers=["newcomb1881","hill1995","klayman1987"],film=F("The worn pages"),quiz="")

L["d1"]=dict(
lead="A model is the shortest part of the way. Before it stands a question that somebody really has, and after it a person who does something differently the next morning. If one end is missing, the middle is worth nothing.",
data=[],
understand=r'''
<h2>A baker does not need a forecast</h2>
<p>A bakery throws away bread every evening, and on Saturdays it is sold out at noon. Can data help? Most people begin at once: collect data, build a model, improve it by one percent.</p>
<p>But the baker does not need a forecast. At four in the morning he needs one number: <b>how many loaves go into the oven?</b> Everything else follows from this sentence. When must the number be there. Who reads it. What a loaf too many costs, and what a loaf too few.</p>
<h2>The way there and back</h2>
<ul><li><b>Question.</b> Who will do what differently if we know the answer?</li><li><b>Data.</b> Where do they come from, and what do they not show? Here: whoever stands before an empty shelf buys nothing, and is not counted.</li><li><b>Baseline.</b> How good is the simplest rule? “As many as a week ago.”</li><li><b>Model.</b> Better than that?</li><li><b>Decision.</b> From a forecast to a number of loaves.</li><li><b>Watch.</b> Does it still work, after the new shop has opened next door?</li></ul>
[[sim:bakery]]
<h2>Why most of them never help</h2>
<p>Hardly ever because the model was bad. Because nobody had the question. Because the result came two hours too late. Because it was never compared with a simple rule. Because after three months the world had changed and nobody was looking.</p>
<h2>Three things people get wrong</h2>
[[mis:The best model is the one with the smallest error.||The best is the one with which people decide best. That is not always the same one.
More data first, the question will come.||The question tells you which data you need, and often it is only a small part.
When the model runs, the project is finished.||That is when its real life begins.]]''',
master=r'''
<h2>Judge on the future</h2>
[[code:d1_1||Three simple rules and a model]]
<p>The model learned from 550 days and was tested on the 180 days <b>after</b> them. If you mix the days instead, the model gets to see tomorrow, and you will be proud too early. Note also that “the same as yesterday” is worse than the plain mean: Sunday does not follow Saturday.</p>
<h2>From the forecast to the decision</h2>
<p>A loaf costs 1 to bake and sells for 4. One too many costs 1. One too few costs 3, the profit that got away. The two errors are not equally bad. So the best number is not the middle of the forecast:</p>
[[eq:P(\text{demand}\le b)=\frac{\text{price}-\text{cost}}{\text{price}}||Bake so many that the bread is enough with this probability. Here 3/4: enough on three days out of four.]]
[[code:d1_2||How many more than the forecast?]]
<p>The most accurate forecast brings 331.5 per day. Eight loaves more, a “worse” number, bring 334.2.</p>
<h2>How to choose the measure</h2>
[[table:The measure follows the decision||Decision|What counts|Measure||how many loaves|too many costs less than too few|money per day||which patients first|the order, not the number|how many of the ill are at the top||is this mail spam|a lost letter is worse than a spam mail|errors, weighted by their damage||does the new shelf help|the difference that we cause|a comparison by lot]]
<h2>What you must believe</h2>
<ul><li><b>Tomorrow is like the past.</b> Until it is not. So measure on, every week.</li><li><b>What was recorded is what was asked for.</b> Sales are not demand if the shelf was empty.</li><li><b>Somebody uses it.</b> Go there and watch.</li></ul>
<h2>Exercises</h2>
[[ex:A newspaper costs 2 and sells for 2.50. On what share of the days should the pile be enough?||0.5 / 2.5 = 20%. With so small a profit one should be sold out on most days.]]
[[ex:Your model is off by 9 loaves on average, the rule “as a week ago” by 9.3. What do you recommend?||The rule. The gain is tiny, and a model must be maintained, explained and watched.]]
[[ex:A model for sales learned from days on which the shelf was often empty by noon. Which error will it make?||It takes sales for demand, forecasts too little, so less is baked, and the shelf is empty even sooner.]]''',
discover=r'''
<h2>The question</h2>
<p>You have one month. Do you spend it on a better model, or on the questions around it? Let the bakery answer. The days are invented, with a rhythm of the week, a slow trend and chance. So we know the truth, and can count exactly what each improvement is worth.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What counts?</b> Money earned per day, and not the error of the forecast.</li><li><b>What is the upper limit?</b> Somebody who knows the future.</li><li><b>Guess:</b> what costs more, a weaker model or a forecast that arrives too late?</li></ol>
[[code:d1_3||Better model, better question, too late, unnoticed]]
<h2>Read the result carefully</h2>
<p>The step from the simple rule to the model brings about 9 a day. Asking the right question of the simple rule, and baking the right surplus, brings 6, without any model. Knowing the future would bring 350, and so nobody can earn more than 16 on top of our best.</p>
<p>And now the other side. If the forecast comes two hours too late, 29 a day are lost: more than everything the model has brought. If a new shop takes 30% of the customers, less is earned in any case. But if nobody notices, another 32 a day are thrown away with the unsold bread.</p>
<h2>Try to break it</h2>
<ul><li>Set the price to 1.5. Does the right surplus become negative?</li><li>Record sales instead of demand: <code>np.minimum(bake, asked)</code>. Let the model learn from that, bake, record, learn again. What happens after ten rounds?</li></ul>
<h2>Limits</h2>
<ul><li>In our bakery an unhappy customer comes back the next day. In reality some do not.</li><li>“Most models never help anyone” is what many people in this field report. There is no reliable count of it, and the percentages that go round are mostly without a source.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a number that you receive regularly. Who does something differently because of it? If nobody does, stop it.</li><li>Before your next project, write one sentence: “If we knew …, then … would … by …”.</li><li>Find a forecast that you use, for example for the weather. Which of its errors is worse for you? Do you decide accordingly?</li></ol>''',
papers=["paleyes2022","sculley2015","breimantwo2001"],film=F("Eight loaves more"),quiz="")
