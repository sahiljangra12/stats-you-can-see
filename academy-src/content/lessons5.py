"""The remaining lessons, second part: one beginning in five schools. Same form as lessons4.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts4.py
L["m8"]=dict(
lead="Speed needs a distance and a time. In a single instant there is neither. Calculus is the art of answering all the same, and of getting the answer exactly right.",
data=[],
understand=r'''
<h2>The photo has no speed</h2>
<p>Take a photo of a runner. It shows where he is. It does not show how fast he is. For that you need a second photo, a little later: distance divided by time. But then you have the speed <b>between</b> the photos, and not the speed at one of them.</p>
<p>So take the second photo sooner. And sooner still. The distance shrinks, the time shrinks, and their quotient does something surprising. It comes to rest.</p>
[[sim:slope]]
<h2>Zoom in until it is straight</h2>
<p>There is a second way to see it. Draw the way against the time. The curve bends. Now look at a small piece with a magnifying glass, and then at a smaller one. In the end every smooth curve looks like a straight line. The steepness of that line is the speed at this instant. It is called the <b>derivative</b>.</p>
<h2>And back again</h2>
<p>If you know the speed at every instant, you can get the way back. Cut the time into thin slices. In each slice the speed hardly changes, so speed times time gives a small piece of the way. Add all pieces. This sum is called the <b>integral</b>. Cutting and adding undo each other. That is the main theorem of calculus, and it is the reason why one idea serves for both.</p>
<h2>Three things people get wrong</h2>
[[mis:The derivative is zero divided by zero.||It is never calculated at zero. One asks where the quotient is going while the step becomes smaller.
If something is zero, it is not changing.||A ball at its highest point has the speed zero, and its speed is changing all the time.
The smaller the step, the better the result.||On paper, yes. In a computer, a step that is too small destroys the digits.]]''',
master=r'''
<h2>The definition</h2>
[[eq:f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}||How much the output changes, divided by how much the input changes, and where this goes when the change becomes smaller and smaller.]]
<p>For the falling stone it can be done by hand. After $t$ seconds it has fallen $4.9\,t^2$ metres:</p>
[[eq:\frac{4.9\,(t+h)^2-4.9\,t^2}{h}=\frac{4.9\,(2th+h^2)}{h}=9.8\,t+4.9\,h||The h below the line cancels. What remains is 9.8 t, and a rest that vanishes with h.]]
[[code:m8_1||The speed after exactly two seconds]]
<p>Look at the digits: the error is $4.9\,h$. A tenth of the step, a tenth of the error.</p>
<h2>Four rules do most of the work</h2>
[[table:From a function to its slope||Function|Derivative|Why||a power: x³|3x²|each of the three factors changes once||a sum: f + g|f′ + g′|changes add up||a chain: f(g(x))|f′(g(x)) · g′(x)|two gear wheels: their factors multiply||e to the x|e to the x|it grows as fast as it is large]]
<p>The third is the <b>chain rule</b>. A neural network is one long chain, and learning means applying this rule from the end to the beginning.</p>
<h2>Adding up thin strips</h2>
[[eq:\int_a^b f'(x)\,dx=f(b)-f(a)||Add up all small changes between a and b, and you get the whole change.]]
[[code:m8_2||Slope, area, and a step that is too small]]
<p>The last lines are a warning. With $h=10^{-14}$ the answer is 19.9 instead of 19.6. The two distances agree in nearly all of their 16 digits, and their difference consists mostly of rounding. Good programs take a middle step, or they apply the rules themselves, which is called automatic differentiation.</p>
<h2>What you must believe</h2>
<ul><li><b>The curve is smooth here.</b> At a corner, the left and the right give different answers, and there is no derivative.</li><li><b>There really is a curve.</b> A share price on a screen jumps. Zooming in does not make it straight.</li></ul>
<h2>Exercises</h2>
[[ex:A stone falls 4.9 t² metres in t seconds. How fast is it after 3 seconds, and how far has it fallen?||9.8 · 3 = 29.4 metres per second, and 4.9 · 9 = 44.1 metres.]]
[[ex:Find the derivative of x² + 5x at x = 2.||2x + 5, so 9.]]
[[ex:A tank fills with 6 litres per minute at first, and with one litre per minute less after each minute, evenly. How much is in it after 6 minutes?||The speed falls in a straight line from 6 to 0. The area is a triangle: 6 · 6 / 2 = 18 litres.]]''',
discover=r'''
<h2>The question</h2>
<p>How fast was the fastest human being at his fastest instant? In Berlin in 2009 Usain Bolt ran 100 metres in 9.58 seconds. That is 10.44 metres per second on average. But he began with zero, so for a while he must have been much faster. The times at every ten metres have been published. That is all we have: eleven photos.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What do we have?</b> Averages over ten metres. Nobody has measured an instant.</li><li><b>Shorter pieces would be better. Or not?</b> The times are rounded to a hundredth of a second. Ten metres take him about 0.81 seconds.</li><li><b>Guess.</b> How much can a rounding of half a hundredth do to the speed?</li></ol>
[[code:m8_3||The splits, and how much they tremble]]
<h2>Read the result carefully</h2>
<p>The fastest piece lies between 60 and 70 metres: 12.35 metres per second, more than 44 kilometres per hour. But the rounding alone leaves everything between 12.23 and 12.47 open. Over 20 metres the answer is much steadier, but it is an average over a longer way. And in one of seven of the races that fit these times, another piece was the fastest.</p>
<p>This is the dilemma of every real derivative. A long piece hides the peak. A short piece enlarges the error. A laser that measured him a hundred times a second gave 12.32 metres per second at the highest, after the noise had been smoothed. That too is a decision, and not an instant.</p>
<h2>Try to break it</h2>
<ul><li>Round the times to tenths. What is left of the peak?</li><li>Add the reaction time of 0.146 seconds to the first piece only. Which of the numbers change?</li></ul>
<h2>Limits</h2>
<ul><li>A runner is not a point. His body speeds up and slows down with every step, and it depends on which part of him one measures.</li><li>We let every rounding error be equally likely and independent.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Film a ball that rolls down a slope, and write down its place in every tenth picture. Calculate the speed, and the change of the speed. Which of the two trembles more?</li><li>Take the temperature of a day by the hour. When did it rise fastest? How sure can you be?</li><li>Read how long it took until “smaller and smaller” was defined properly. What did people do in the 150 years before?</li></ol>''',
papers=["stuhec2023","grabiner1983","baydin2018"],film=F("The fastest instant"),quiz="")

L["s1"]=dict(
lead="A mean is a sentence about a crowd. It may be true and still tell you nothing. Ten minutes of looking cost little, and they save you from the mistakes that no formula will ever report.",
data=["gapminder.csv"],
understand=r'''
<h2>Four strangers with the same passport</h2>
<p>Four small sets of data. In each, the mean is the same, the spread is the same, the correlation is the same, and the best line is the same. Every program would print the same report four times. So they are the same?</p>
<p>Francis Anscombe published them in 1973. Draw them, and you see a cloud, a curve, a straight line with one stray point, and a wall with one point far away. Four different stories. The numbers had not lied. Nobody had asked them the right question.</p>
[[sim:quartet]]
<h2>What to look for</h2>
<ul><li><b>The shape.</b> One hill or two? A long tail?</li><li><b>The strange ones.</b> Which points stand alone? Are they mistakes, or are they the news?</li><li><b>The gaps.</b> What is missing? What appears twice?</li><li><b>The order.</b> Does something change with time?</li></ul>
<p>The statistician John Tukey called this exploring. He compared it with the work of a detective, who first collects traces. Only later comes the court, with its tests and its rules of evidence.</p>
<h2>One number for the middle, one for the spread</h2>
<p>You will still need numbers. The <b>mean</b> balances everything and is pulled by every extreme. The <b>median</b> only counts who stands in the middle, and does not care how far away the richest is. If the two differ a lot, the picture has a tail, and you should look at it.</p>
<h2>Three things people get wrong</h2>
[[mis:Pictures are for the final report.||Pictures are for the beginning. The report is for others, the first picture is for you.
A strange value is an error and may be deleted.||First find out where it comes from. The most important value in this lesson looks like an error.
Whoever has looked can now test what he saw.||What you found by looking needs new data to be tested. Otherwise you test your own memory.]]''',
master=r'''
<h2>What the numbers keep, and what they lose</h2>
[[eq:\bar x=\frac1n\sum_{i=1}^n x_i,\qquad s=\sqrt{\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2}||The mean, and roughly how far a value lies from it.]]
[[eq:r=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{(n-1)\,s_x\,s_y}||The correlation: how closely the points follow a straight line. It knows no other shape.]]
<p>Eleven points in a plane are 22 numbers. Mean, spread and correlation keep five. So there must be endlessly many pictures behind the same five.</p>
[[code:s1_1||Four reports that cannot be told apart]]
[[code:s1_2||The same four, drawn with letters]]
<p>Read the last two lines. In the third set, all points but one lie on a line. In the fourth, a single point holds up the whole line: take it away, and there is no spread in x left, and so no slope at all. Such a point has <b>leverage</b>.</p>
<h2>A routine for ten minutes</h2>
<ol><li>How many rows, how many columns, and what is one row?</li><li>What is missing, and is it missing at random?</li><li>Look at the smallest and the largest value of each column. Are they possible?</li><li>Draw each column alone. Then the important pairs.</li><li>Draw everything against time, or against the order in which it was collected.</li><li>Write down three things that surprise you, before you calculate anything.</li></ol>
<h2>What you must believe</h2>
<ul><li><b>You will see something, even in noise.</b> Eyes are made to find patterns. That is why looking raises questions and does not answer them.</li><li><b>What you see depends on how you draw.</b> Change the width of the bars once, and look again.</li></ul>
<h2>Exercises</h2>
[[ex:Incomes in a street: 20, 22, 25, 28, 30. A billionaire with 1,000,000 moves in. What happens to mean and median?||The mean rises from 25 to 166,687.5. The median goes from 25 to 26.5.]]
[[ex:Two groups have the mean 50 and the spread 10. One has one hill, the other has two. Which picture shows it at once, and which number does?||A histogram shows it. Neither the mean nor the spread does.]]
[[ex:In a table of ages you find 999 eleven times. What do you do?||Ask. It is very probably a code for “not known”. Treat it as missing, and write down that you did.]]''',
discover=r'''
<h2>The question</h2>
<p>Here is a real table: life expectancy in 142 countries, every five years from 1952 to 2007. The mean rises every single time, from 49 to 67 years. A report could end here: “The world is living longer.” That is true. What has this sentence swallowed?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What would surprise you?</b> If things get better everywhere, there are no steps downward.</li><li><b>How would you find them?</b> Look at the change and not at the level, for every country alone.</li><li><b>Guess.</b> There are 1,562 steps in the table. How many lead down?</li></ol>
[[code:s1_3||Looking for what the mean has swallowed]]
<h2>Read the result carefully</h2>
<p>102 of 1,562 steps lead down. Behind the smooth mean lie catastrophes. The deepest is Rwanda, down by 20 years to 23.6. Cambodia fell to 31.2 in the years of the Khmer Rouge. China fell in the years of the great famine. And in southern Africa several countries lost ten years and more around 2000, when AIDS came.</p>
<p>A value of 23.6 looks like a typing error, and a careful assistant might have deleted it. But also be careful the other way round. The genocide in Rwanda was in 1994, and the row says 1992. Such numbers are often estimates for a span of several years, and they are not a register of deaths. The table does not tell you that. You only learn it if you ask where a number comes from.</p>
<h2>Try to break it</h2>
<ul><li>Weigh each country by its population. Does the mean still rise in every step?</li><li>Look at the steps up instead. Which country gained most, and when?</li></ul>
<h2>Limits</h2>
<ul><li>We looked at 1,562 steps and show the ten worst. Whoever looks for extremes will always find some. That they lie together in place and time is what makes them believable.</li><li>The causes named here are history, and not a result of this table.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a table that you know well, and follow the routine of ten minutes. What did you not know?</li><li>Find a news story with a mean in it. Which picture would you ask for?</li><li>Build your own quartet: change the third set so that it looks like your initial and keeps the mean and the spread.</li></ol>''',
papers=["anscombe1973","matejka2017"],film=F("Four pictures"),quiz="")

L["s2"]=dict(
lead="A new fact should change your mind. The question is by how much. There is one rule for it, it is more than 250 years old, and it works for illnesses, for spam and for a ship at the bottom of the sea.",
data=[],
understand=r'''
<h2>The place where it was not</h2>
<p>A ship has sunk. Nobody knows where. But people know something: its last message, the wind, the current. So they divide the sea into squares and write a number into each: how probable is it that the wreck lies here? Together the numbers make 100%.</p>
<p>Then they dive where the number is highest. And find nothing.</p>
<p>Was that for nothing? No. The number in this square goes down, because one would probably have seen the wreck. It does not go to zero, because one can miss something in the dark. And all other numbers go up a little. The map has learned from a failure.</p>
[[sim:wreck]]
<h2>Before, after, and how well it fits</h2>
<p>That is the whole of Bayes’ theorem. What you believed <b>before</b>. How well the new fact <b>fits</b> each possibility. And what you should believe <b>after</b>. Possibilities that would have made the fact likely gain. The others lose.</p>
<h2>Why a good test can mislead</h2>
<p>One person in a thousand has an illness. A test finds everybody who has it, and it is wrong for 5% of the healthy. You test positive. How likely is it that you are ill?</p>
<p>Do not calculate. Imagine 1,000 people. One is ill, and tests positive. Of the 999 healthy ones, about 50 test positive too. So there are 51 people with a positive test, and one of them is ill: about 2%.</p>
<h2>Three things people get wrong</h2>
[[mis:The test is right in 95% of cases, so I am ill with 95%.||These are two different questions. Of all ill people, how many test positive? Of all who test positive, how many are ill?
Finding nothing tells us nothing.||It lowers what you should have seen by now, and raises the rest.
Whoever begins with an opinion is not objective.||Everybody begins somewhere. Honest is to write it down, and to let the facts move it.]]''',
master=r'''
<h2>Probability with a condition</h2>
[[eq:P(A\mid B)=\frac{P(A\text{ and }B)}{P(B)}||Look only at the cases in which B is true. How many of them have A as well?]]
<p>From this it follows in one line, because “A and B” is the same as “B and A”:</p>
[[eq:P(H\mid D)=\frac{P(D\mid H)\,P(H)}{P(D\mid H)\,P(H)+P(D\mid\lnot H)\,P(\lnot H)}||After = how well the fact fits, times before, divided by all ways in which the fact could have come about.]]
[[code:s2_1||The test, counted and calculated]]
<p>Read the table at the end. The same test, the same result: after it you may be at 2% or at 95%. What decides is where you stood before.</p>
<h2>The short form</h2>
[[eq:\frac{P(H\mid D)}{P(\lnot H\mid D)}=\frac{P(D\mid H)}{P(D\mid\lnot H)}\cdot\frac{P(H)}{P(\lnot H)}||New odds = strength of the evidence, times old odds.]]
<p>The middle factor is called the <b>likelihood ratio</b>. It belongs to the fact alone, and not to your opinion. For our test it is 1 / 0.05 = 20.</p>
[[code:s2_2||One fact after the other]]
<p>Three positive tests, and 0.1% has become 89%. But see the last line. If the second test is misled by the same thing as the first, it is not a second fact. It is the first one, heard twice.</p>
<h2>What you must believe</h2>
<ul><li><b>All possibilities are on the map.</b> If the wreck lies outside of the squares, the rule will move your belief from wrong to wrong, with great care.</li><li><b>Nothing begins at zero.</b> What is impossible before stays impossible after, whatever happens.</li><li><b>The facts are independent, given the truth,</b> if you multiply their factors.</li></ul>
<h2>Exercises</h2>
[[ex:Of 100 mails 40 are spam. The word “prize” is in 50% of the spam and in 5% of the others. A mail contains it. How likely is it spam?||20 spam mails and 3 others contain it. 20 / 23 = 87%.]]
[[ex:Two squares, 50% each. You dive in the first, would have found the wreck with 80%, and see nothing. Where do you stand?||0.5 · 0.2 = 0.10 against 0.50. So 17% to 83%.]]
[[ex:A coin is either normal or has heads on both sides, one to one. Three times heads. What now?||The evidence is 1 against 1/8, so 8 to 1, that is 89% for the false coin.]]''',
discover=r'''
<h2>The question</h2>
<p>Is it worth the trouble to calculate the map anew after each empty dive? One could simply go through the squares row by row. Or one could trust the first map and look again and again where the number was highest. Let 3,000 ships sink, and see who finds them.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is a dive worth?</b> In the right square it finds the wreck 7 times in 10.</li><li><b>What is a fair comparison?</b> All three searchers get the same map and the same wrecks.</li><li><b>Guess:</b> how many wrecks does each find within 30 dives?</li></ol>
[[code:s2_3||Three ways to search the sea]]
<h2>Read the result carefully</h2>
<p>Row by row, 27% are found within 30 dives. With learning, 51%. And the one who trusts the first map and never changes it finds 4%, no matter how long he dives. He began with the best information and did worst of all.</p>
<p>The rule behind the winner is a single line of the program: <code>p[k] *= 1 - see</code>. Multiply the searched square by the chance to have missed the wreck, then make the sum 1 again. In 1968 the submarine Scorpion was searched for in the Atlantic with maps of this kind.</p>
<h2>Try to break it</h2>
<ul><li>Make the map wrong: let the ships sink around another place than the map says. When does row by row win?</li><li>Lower <code>see</code> to 0.2. What happens to the difference?</li></ul>
<h2>Limits</h2>
<ul><li>All squares are equally easy here. In reality some are deep, and one compares what a dive finds with what it costs.</li><li>We know that a dive finds 7 of 10. In reality this number is itself a guess.</li></ul>
<h2>Your own investigation</h2>
<ol><li>The next time you search for your keys: write down five places with numbers. Change them after every place that was empty.</li><li>Ask five people the question with the test, first with percentages, then with 1,000 people. Compare.</li><li>Take a belief of yours and name a fact that would have to lower it. By which factor?</li></ol>''',
papers=["casscells1978","gigerenzer1995"],film=F("Where it was not"),quiz="")

L["c1"]=dict(
lead="A computer does not understand you. It does what you say, and not what you mean. Whoever can explain something to it has understood it himself.",
data=[],
understand=r'''
<h2>Go and fetch the milk</h2>
<p>“Go to the kitchen, and if there is milk, bring some.” A child knows what to do. A robot asks: what is a kitchen? How do I go? What if the door is closed? And if there is no milk, do I come back at all?</p>
<p>Programming does not begin with a language. It begins with this kind of question. You have to find the steps that you no longer notice yourself.</p>
[[sim:robot]]
<h2>Three words are enough</h2>
<ul><li><b>Then.</b> First this, then that. The order counts.</li><li><b>If.</b> Look, and decide: one way or the other.</li><li><b>Again.</b> Repeat it, until something is true.</li></ul>
<p>Every program that has ever been written can be built from these three. What makes it hard is not the words. It is to know what is true at each moment.</p>
<h2>Divide until it is easy</h2>
<p>Nobody can write “plan a journey”. But one can write “find the next train”. Cut the large task into pieces, until each piece is so small that you could explain it to a stranger in one sentence. Give each piece a name. Then you may forget how it works inside, and that is the greatest relief in this craft.</p>
<h2>Three things people get wrong</h2>
[[mis:The computer made a mistake.||Almost always it did exactly what it was told.
Good programmers write without errors.||They expect errors, and work in small steps so that they find them at once.
First I learn the whole language, then I begin.||With a dozen words of Python you can solve real tasks. The rest you look up.]]''',
master=r'''
<h2>A machine with three words</h2>
<p>Here is the robot. It stands somewhere and looks in some direction: that is its <b>state</b>, four numbers. Each word changes the state in one exact way.</p>
[[code:c1_1||A robot that takes you at your word]]
<p>Look at the third run. A small <code>f</code> instead of a large one, and the robot stops. It does not guess what you meant. That feels stubborn, and it is a gift: a machine that guesses is much harder to trust.</p>
<h2>Names, loops, and one trap</h2>
[[code:c1_2||The biggest number, and a secret one]]
<p><code>biggest</code> is correct for every list with at least one number, and one can say why: after each round, <code>best</code> is the biggest of all numbers seen so far. Such a sentence, true before and after every round, is called an <b>invariant</b>. It is the induction from the lesson on proof, in working clothes.</p>
<p>The hasty version passes the first test and fails the second. So test the edges: nothing, one, all equal, all negative.</p>
<h2>How much work is it?</h2>
[[eq:\text{guesses}\le\lceil\log_2 n\rceil||Halve what is left with every question. For a million numbers, twenty questions are enough.]]
<p>One by one, or by halves: both are correct. One needs up to a million steps, the other twenty. The idea is worth more than a faster machine.</p>
<h2>What you must believe</h2>
<ul><li><b>The task can be stated exactly.</b> “Find the best song” cannot, before somebody says what best means.</li><li><b>The input is what you think it is.</b> Halving works only if the numbers are in order.</li></ul>
<h2>Exercises</h2>
[[ex:Where does the robot stand after FFLFFLF, if it begins at (0, 0) and looks up?||Two up: (0, 2). Left, two: (−2, 2). Left again, now down, one: (−2, 1).]]
[[ex:Write in words how you find out whether a number appears twice in a list.||Keep a set of the numbers seen. For each number: if it is already in the set, answer yes; otherwise put it in. At the end answer no.]]
[[ex:How many questions does the method of halves need at most for 1,000 numbers?||10, because 2 to the power of 10 is 1,024.]]''',
discover=r'''
<h2>The question</h2>
<p>There is a famous instruction for mazes: put your right hand on the wall, and never take it off. It is short, it needs no memory and no map. Does it always lead to the middle?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What does “always” mean?</b> In every maze. So one counterexample is enough.</li><li><b>How do we notice failure?</b> If the walker is in the same place and looks in the same direction as before, he will do the same again. He goes round for ever.</li><li><b>What may differ between mazes?</b> In some there is exactly one way between two places. In others there are rings.</li></ol>
[[code:c1_3||The right hand on the wall, in 2,000 mazes]]
<h2>Read the result carefully</h2>
<p>In mazes without rings it works 500 times out of 500. Here the walls all hang together, and whoever follows them passes every place. That is a proof, and not just luck. But with more broken walls the rate falls: 454, 295, 85. Now there are walls that stand alone in the middle, and the hand on the outer wall never touches them.</p>
<p>So the instruction was not wrong. It had a condition that nobody had written down. Most mistakes in programs are of this kind.</p>
<h2>Try to break it</h2>
<ul><li>Let the goal lie at the edge instead of in the middle: replace (5, 5) by (10, 10). What happens to the rate, and why?</li><li>Use the left hand. Must the rates be the same?</li></ul>
<h2>Limits</h2>
<ul><li>Our mazes are drawn by one particular method. Garden mazes are built by people who want to mislead you.</li><li>A walker with chalk who marks where he has been can solve every maze. We gave ours no chalk.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down how to make a cup of tea. Give it to a friend who does exactly what it says and nothing else.</li><li>Give the robot in the experiment a fourth word. Which one makes your programs shortest?</li><li>Read the first pages of Turing’s paper of 1936. His machine has even fewer words. What can it do?</li></ol>''',
papers=["wing2006","turing1936"],film=F("The robot that took me at my word"),quiz="")

L["t1"]=dict(
lead="Some of your assumptions you have chosen. The dangerous ones are those that you never noticed. This lesson is about digging down to the ground, and building up again from there.",
data=[],
understand=r'''
<h2>Why are there no giants?</h2>
<p>In stories, giants look like us, only larger. Ten times as tall, why not? Nobody asks, because nobody noticed that something was assumed: that size does not matter.</p>
<p>So begin at the ground. Ten times as tall, ten times as wide, ten times as deep: that is a thousand times the weight. But a bone is as strong as its cross-section, and that has grown only a hundred times. Each piece of bone carries ten times as much. The giant would stand as you would with nine others on your shoulders. Galileo wrote this down in 1638, and it explains why an elephant is not a large mouse.</p>
<h2>Three questions that lead down</h2>
<ul><li><b>How do I know that?</b> Measured, derived, or only heard?</li><li><b>What would have to be true for the opposite?</b> Here hidden assumptions come to light.</li><li><b>What remains if I leave out everything that is only habit?</b></li></ul>
<h2>The assumption that nobody had chosen</h2>
<p>Until 1905 everybody was sure that time passes equally fast for all. It was not in the textbooks as an assumption. It was too obvious to be written down. Albert Einstein began with two statements that he took seriously, and asked what follows from them. What followed was that this third one had to go.</p>
<p>His thought fits into a clock made of light: a flash that runs up to a mirror and down again.</p>
[[sim:lightclock]]
<h2>Three things people get wrong</h2>
[[mis:Thinking from the ground means ignoring what others know.||It means knowing which part of it is measured and which is habit.
Everything can be derived from first principles.||From the laws of atoms nobody has derived a cat. At every level there are new laws.
If a conclusion sounds absurd, the derivation is wrong.||Perhaps. Or one of your assumptions is. Then measure.]]''',
master=r'''
<h2>Scaling, written down</h2>
[[eq:\text{load}=\frac{\text{weight}}{\text{area}}\propto\frac{k^3}{k^2}=k||Make something k times as large, and every piece of it must carry k times as much.]]
[[code:t1_1||A giant, from the ground up]]
<h2>A clock made of light</h2>
<p>Two statements, and nothing else. <b>First:</b> in a train that moves evenly, nobody can find out from inside whether it moves. <b>Second:</b> light has the same speed for everybody.</p>
<p>In the train, the flash goes up and down. Seen from outside, the mirror moves on while the flash is on its way. So the flash runs along a slope, and a slope is longer. The same speed and a longer way: it takes more time. With the height 1, the speed of light 1 and Pythagoras:</p>
[[eq:t^2=1+v^2t^2\quad\Rightarrow\quad t=\frac{1}{\sqrt{1-v^2}}||The way of the light, squared, is the height squared plus the way of the clock squared. Solve for t. It is always more than 1.]]
[[code:t1_2||How slowly does a moving clock tick?]]
<p>In an express train the difference is so small that twelve decimals do not show it. That is why nobody had missed it. The habit was not stupid. It had simply never been tested where it fails.</p>
<h2>What you must believe</h2>
<ul><li><b>The two statements.</b> They were not proved in 1905. They were chosen, openly, and then tested.</li><li><b>That one clock speaks for all.</b> If a moving watch ran differently from a moving light clock, one could notice the movement from inside. The first statement forbids that.</li></ul>
<h2>Exercises</h2>
[[ex:A model aeroplane is a tenth as long as the real one, of the same material. How do its weight and its wing area compare?||A thousandth of the weight and a hundredth of the wing. Each piece of wing carries a tenth of the load. Models fly easily, and that proves little.]]
[[ex:How long does a second last on a clock that moves with 60% of the speed of light?||1 / √(1 − 0.36) = 1 / 0.8 = 1.25 seconds.]]
[[ex:“We have always done it this way.” Turn this sentence into something that can be tested.||For example: “If we leave out step 3 for a month, the number of errors rises.”]]''',
discover=r'''
<h2>The question</h2>
<p>Does time really pass more slowly for something that moves? You need a clock that is fast enough. Nature sends one. High above us, cosmic rays make small particles, muons. They live for 2.2 millionths of a second on average. In 1963 David Frisch and James Smith counted them on Mount Washington, 1,917 metres high, and then near the sea.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What are the two predictions?</b> One with the old habit, one without it.</li><li><b>Are they far enough apart?</b> Otherwise the experiment is not worth it.</li><li><b>Guess.</b> On the mountain there are 563 in an hour. How many arrive below?</li></ol>
[[code:t1_3||563 on the mountain. And near the sea?]]
<h2>Read the result carefully</h2>
<p>If time were the same for all, the way down would last almost three lifetimes, and about 30 would arrive. About 412 were counted. With the slow clock the calculation gives 423, or 399 if one takes into account that the air slows them down. Between 30 and 400, no fine statistics are needed.</p>
<p>That is the reward for thinking from the ground. Not only a surprising sentence, but a number that could have been wrong.</p>
<h2>Try to break it</h2>
<ul><li>Which lifetime would the muons need, so that the old habit gives 412 as well? Why is this way out closed? (The two also measured how long muons live when they lie still.)</li><li>Let <code>v</code> be 0.90. How large is the difference between the predictions now?</li></ul>
<h2>Limits</h2>
<ul><li>Our correction for the air is rough: the middle between the factors above and below.</li><li>We use the counts as they are reported in summaries. The paper describes how the particles were selected by their speed, and that is the hard part.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a rule from your work or your school. Ask “how do we know that?” five times in a row. Where does the ground begin?</li><li>Estimate from the ground how many breaths you take in a year. Then find a way to check it.</li><li>Read Anderson’s essay “More is different”. Where does he say that digging down stops helping?</li></ol>''',
papers=["einstein1905","frisch1963","anderson1972"],film=F("The question nobody asked"),quiz="")
