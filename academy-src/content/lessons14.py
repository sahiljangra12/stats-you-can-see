"""The remaining lessons, eleventh part: attacking your own result, making models fit, learning by trying and creating from noise, speed, measuring people. Same form as lessons13.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts13.py
L["r11"]=dict(
lead="Your result is finished, and it is beautiful. Now try to destroy it. If you do not, somebody else will.",
data=["jobs.csv"],
understand=r'''
<h2>Twenty-nine teams, one table</h2>
<p>Do football referees show the red card more often to players with darker skin? In a study printed in 2018, <b>29 teams</b> of researchers received the very same table and the very same question. Twenty of them found a clear effect, nine did not. None of them had cheated, and none had made a silly mistake. They had only made different sensible choices.</p>
<p>A single paper shows one of these choices. It does not show the other twenty-eight. So whoever wants to be believed has to walk the other ways himself, and show <b>all</b> of them.</p>
<h2>How strong would the hidden cause have to be?</h2>
<p>In the 1950s, it was clear that smokers fall ill with lung cancer far more often. The great statistician Ronald Fisher, himself a smoker, objected: perhaps there is a <b>gene</b> that makes people smoke and also makes them ill. One could not disprove it.</p>
<p>Jerome Cornfield did something better in 1959. He calculated how strong this gene would have to be. If smokers fall ill nine times as often, then the gene would have to be at least <b>nine times as frequent</b> among smokers. Nobody knew of anything like that. The objection was still possible, but it had a price now.</p>
[[sim:hidden]]
<h2>Can somebody else do it again?</h2>
<p>In 2015 a large group repeated 100 studies from psychology. Of the originals, 97 of 100 had found a clear effect. Of the repetitions, only 36.</p>
<h2>Three things people get wrong</h2>
[[mis:Somebody could always object, so nothing is certain.||An objection without a size is only a sentence. Ask how strong the hidden cause would have to be.
I have used the usual method, so my choices do not matter.||Try the others. If the result survives, say so. If it does not, say so even more clearly.
My program runs again and gives the same number, so it is true.||Then it can be repeated. Whether it is true, only new data can say.]]''',
master=r'''
<h2>All sensible ways at once</h2>
<p>A job programme in the 1970s: what did it bring? We take three choices that every researcher has to make. With whom does one compare? Which people belong to it? What does one hold equal? That makes 30 ways.</p>
[[code:r11_1||Thirty ways to one answer]]
<p>Against people who were <b>not drawn in the lot</b>, all 15 ways say nearly the same: between 1,563 and 2,156 dollars more in a year. Against people from a survey, the answer runs from <b>−635</b> to +2,057. With the same table one could have written “it does harm” or “it helps a lot”. The choices do not matter where chance has drawn. Where it has not, they decide.</p>
<h2>The price of an objection</h2>
[[eq:E=RR+\sqrt{RR\,(RR-1)}||If the risk is RR times as high, a hidden cause would have to be linked with both, the group and the illness, at least E times as strongly, to explain everything away.]]
[[code:r11_2||How strong would it have to be?]]
<p>John Snow’s dirty water made cholera 8.4 times as frequent. To explain that away, both links would need a strength of 16. A finding of 1.3 needs only 1.9, and its lower limit 1.05 only 1.3. Things like that can be found anywhere.</p>
<p>The lower table is the test. Where both links are 16, nothing at all looks like 8.26 times. That fits.</p>
<h2>What you must believe</h2>
<ul><li><b>All ways that you count are sensible.</b> Thirty nonsense ways prove nothing, neither for nor against.</li><li><b>The ways are not independent.</b> 15 of 15 is not 15 proofs. It is the same people, seen 15 times.</li><li><b>The E-value says how strong,</b> not how likely. For that one has to know the subject.</li></ul>
<h2>Exercises</h2>
[[ex:A study finds a risk 2 times as high. What is E?||2 + √2 = 3.41.]]
[[ex:A trait is 4 times as frequent in the group and makes illness 4 times as frequent. How much can it explain at most?||4 · 4 / (4 + 4 − 1) = 2.29 times.]]
[[ex:You have 3 ways to clean the data, 4 choices of columns and 2 methods. How many ways are there?||24.]]''',
discover=r'''
<h2>The question</h2>
<p>Many programs begin with a starting number for chance. Suppose somebody writes in the paper: “We used the number 4.” Everything can be repeated exactly. Is that enough?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>A world</b> in which nothing is going on: two groups, no difference.</li><li><b>Honest:</b> one starting number, fixed before.</li><li><b>Less honest:</b> try 5 or 20, and show the most beautiful one.</li><li><b>Guess:</b> how often does one “find” something then?</li></ol>
[[code:r11_3||The most beautiful starting number]]
<h2>Read the result carefully</h2>
<p>With one starting number, 5% find something, as promised. With the best of five it is 21%, with the best of twenty <b>60%</b>. And the study with the number 4 can be repeated by anybody, to the last digit: t = 2.73. It is <b>reproducible and wrong</b>. The usual value would have been 0.69.</p>
<p>So there are two different questions. Does the same calculation give the same number? That is the least one may expect, and a fingerprint of the data can show it. Does the result come back with other data, other people, another method? That is what makes it knowledge.</p>
<h2>And who pays for it?</h2>
<p>Behind each row of a table stands somebody. Did they agree? Can they be recognised? Who is missing? Who will be treated differently because of your result? These questions belong at the beginning, not in the last paragraph. Since 1947, after the crimes of doctors in the concentration camps, the first rule has been: nobody becomes part of an experiment without agreeing to it freely.</p>
<h2>Try to break it</h2>
<ul><li>Add a fourth choice to the thirty ways: leave out the one percent with the highest pay. How far does the answer move?</li><li>Do the lot comparison with other starting numbers for a random half of the people. How often does the effect vanish?</li></ul>
<h2>Limits</h2>
<ul><li>We have chosen the 30 ways. Somebody else would have chosen others.</li><li>The survey comes from the same years, but not from the same towns.</li><li>The formula of Cornfield, and of VanderWeele and Ding, speaks of one hidden cause. Several weak ones may work together.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take your last result and write down five choices that you could have made differently. Try the one you are most afraid of.</li><li>Give your data and your program to a friend. How long does it take until the same number appears?</li><li>Read a newspaper report about a health risk. How strong would a hidden cause have to be?</li></ol>''',
papers=["silberzahn2018","vanderweele2017","osc2015"],film=F("Destroy your own result"),quiz="")

L["a7"]=dict(
lead="A giant model has cost millions. Now it is to learn your small task. Must one touch every one of its billions of numbers?",
data=["digits.csv"],
understand=r'''
<h2>A note in the margin</h2>
<p>Imagine an encyclopedia with a hundred volumes. It knows nearly everything, but not the special words of your village. Would you print all hundred volumes again? Or would you put a <b>small sheet</b> into it?</p>
<p>Large models are taught new tasks in this way. The finished model stays as it is. Next to its giant tables of numbers one puts two narrow ones. Only these learn. Afterwards one can take the sheet out again, and the old model is back, unharmed. The method was described in 2021 and is called <b>LoRA</b>.</p>
<h2>Why does so little suffice?</h2>
<p>Because a new task mostly does not turn everything upside down. It pushes the old knowledge into <b>a few directions</b>. And a change in a few directions can be written down with few numbers, however large the table is.</p>
[[sim:patch]]
<h2>Fewer digits</h2>
<p>There is a second way to save. Is the weight 0.7312845? Or is 0.7 enough? A model with 70 billion numbers needs 140 gigabytes if each is written with 16 bits. With 4 bits it is 35. Then it fits into one large computer at home. This is called <b>quantization</b>. Surprisingly, the model hardly notices, down to a certain point. Then everything breaks at once.</p>
<h2>Three things people get wrong</h2>
[[mis:One teaches a model facts with it.||Mostly one teaches it a manner: a tone, a form, a task. Facts are better looked up.
Changing everything is always better.||With few examples it easily learns them by heart, and forgets what it could do before.
Half the bits, half the quality.||No. For a long time nothing happens, and then a lot.]]''',
master=r'''
<h2>Two narrow tables</h2>
[[eq:W_{\text{new}}=W+A\,B,\qquad W:\ m\times n,\quad A:\ m\times r,\quad B:\ r\times n||W stays as it is. A and B are narrow. Their product is as large as W, but it has only r directions. To learn: r times (m + n) numbers instead of m times n.]]
<p>We have a small network that reads digits, 4,810 numbers. Then comes writing that <b>slopes</b>. There are only 30 examples of it.</p>
[[code:a7_1||Thirty examples]]
<p>The finished model falls from 93% to 56%. Whoever begins again with 30 examples gets 69%. Whoever builds on the old model and changes everything gets <b>82%</b>. And an addition of rank 1, with 202 numbers instead of 4,810, already brings <b>78%</b>. With 4% of the numbers one gets most of the gain.</p>
<h2>What has really changed?</h2>
[[code:a7_2||Taking the change apart]]
<p>One takes the change of the large table apart into its directions. Four of 64 hold 76% of it, and with these alone one gets 81% instead of 82%. That is why a narrow addition is enough.</p>
<p>The lower table shows the second advantage. After changing everything, the model reads upright digits less well than before: 88% instead of 93%. This is called <b>forgetting</b>. With the addition it forgets as well, as long as it is on. But one can <b>switch it off</b>.</p>
<h2>What you must believe</h2>
<ul><li><b>The old model already knows something useful.</b> For a completely foreign task, a small addition is not enough.</li><li><b>The change has few directions.</b> This can be checked, as above.</li><li><b>The examples are good.</b> Thirty examples with a mistake in them teach the mistake.</li></ul>
<h2>Exercises</h2>
[[ex:A table has 1,000 × 1,000 numbers. How many does an addition of rank 8 need?||8 · 2,000 = 16,000, so 1.6%.]]
[[ex:From which rank on does it no longer pay for a table of 64 × 64?||r · 128 = 4,096, so r = 32.]]
[[ex:A model has 7 billion numbers. How large is it with 4 bits each?||3.5 billion bytes, 3.5 gigabytes.]]''',
discover=r'''
<h2>The question</h2>
<p>How few bits does our network survive? And does it matter how one rounds?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Round all numbers</b> to 8, 4, 3 or 2 bits. With 2 bits there are only three values left: minus, zero, plus.</li><li><b>Two ways:</b> one scale for the whole table, or an own one for each column.</li><li><b>Guess:</b> at how many bits does it break?</li></ol>
[[code:a7_3||Fewer digits]]
<h2>Read the result carefully</h2>
<p>With 8 bits nothing happens, with 4 nothing, with 3 hardly anything. With <b>2 bits</b> the network falls to 37%. With an own scale for each column it still holds 75%.</p>
<p>The last test is the important one for large models. We make one column 30 times as large. Unrounded, the network hardly cares. But with a common scale, this one column sets the measure, and all other numbers are rounded to <b>zero</b>. What remains is 10%, pure guessing. Tim Dettmers and others found in 2022 that large language models really have such wild columns, and that one has to treat them separately.</p>
<p>And a warning. We have only counted how many digits are right. Whether the rounded model makes <b>other</b> mistakes than before, or mistakes for other people, this number does not say.</p>
<h2>Try to break it</h2>
<ul><li>Round only the first table, or only the last one. Which one is more sensitive?</li><li>Take 5 examples instead of 30. Which of the methods suffers least?</li></ul>
<h2>Limits</h2>
<ul><li>Our network is a dwarf. With 4,810 numbers nobody needs to save.</li><li>The sloping digits were made by pushing the lines, not by other people.</li><li>We have looked at the test digits for several ranks. For a real choice one would need a further set.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down a rule in ten sentences that a newcomer in your class would have to know. This is your “addition”.</li><li>Save a photo with less and less quality. At which size do you notice it, and where first?</li><li>Look for a model that one can download. How many numbers does it have, and how many bits for each?</li></ol>''',
papers=["hu2021","dettmers2022","hinton2015"],film=F("A note in the margin"),quiz="")

L["a9"]=dict(
lead="Nobody shows it the right answer. One machine learns from what its mistakes cost. The other one learns to find a picture in snow.",
data=[],
understand=r'''
<h2>Hot and cold</h2>
<p>You know the game: something is hidden, and the others only call “hot” or “cold”. Nobody shows you the way. You try, you listen, you try something else. This is how a dog learns to sit, and how a child learns to walk. A machine can do it, too. It is called <b>reinforcement learning</b>.</p>
<p>Two things make it hard.</p>
<ul><li><b>Try or stay?</b> You know a good restaurant. Do you go there again, or do you try the new one? Whoever never tries never finds the better one. Whoever always tries never eats well.</li><li><b>Whose merit was it?</b> A game of chess is lost after 40 moves. Which one was the mistake?</li></ul>
<p>For the second one there is a beautiful idea: do not wait for the end. If the next place is a little better than you had thought, then <b>the present one is, too</b>. So the news of the goal wanders backwards, one step in each game.</p>
[[sim:cliff]]
<h2>A picture from snow</h2>
<p>The second machine creates something. Take a photo and strew a little noise on it. And again. After many steps, only snow is left, as on an old television. That is easy. Now the machine learns the <b>way back</b>: it sees a noisy picture and guesses what was underneath. If it can do that, one gives it pure snow. It takes away a little noise, and again, and again. In the end there is a picture that never existed.</p>
<p>These are <b>diffusion models</b>. Most programs that paint pictures from words work like this.</p>
<h2>Three things people get wrong</h2>
[[mis:It learns what we want.||It learns what we reward. A cleaning robot that is paid for collected dirt could empty its bag and begin again.
The picture was in the snow.||No. The snow only decides which of the possible pictures it becomes.
It only copies the pictures that it has seen.||It can do both. How much, one has to check.]]''',
master=r'''
<h2>Ten machines, a thousand coins</h2>
[[code:a9_1||Try or stay]]
<p>Whoever never tries anything else gets stuck at a middling machine and wins 552. Whoever tries something in half of the cases knows a lot and wins only 610. With 10% it is 683. Best is what we do in life, too: <b>often at the beginning, then less and less</b>, 696. Nobody reaches the 741 of the one who knew it all.</p>
<h2>The news wanders backwards</h2>
[[eq:Q(s,a)\ \leftarrow\ Q(s,a)+\alpha\,\bigl(r+\max_{a'}Q(s',a')-Q(s,a)\bigr)||Q: what I expect if I do a in the place s. After the step: what I got, plus the best that I expect from the next place. Move the old opinion a little in this direction.]]
<p>This rule is called Q-learning, by Chris Watkins. Each step costs 1, a fall from the cliff costs 100.</p>
[[code:a9_2||Along the cliff]]
<p>The first learner finds the shortest path, 13 steps, right along the edge. But in one of ten steps it still tries something else, and falls again and again: −40 for each game. The second one counts on <b>what it will really do</b>, mistakes included. It takes 17 steps along the far side and gets −29. Which one is right? The first one knows the better plan. The second one knows itself better.</p>
<h2>What you must believe</h2>
<ul><li><b>The reward says what one wants.</b> This is the hardest point, and no program can check it.</li><li><b>One may try.</b> With a game that is fine. With patients or in traffic it is not.</li><li><b>The place says everything that counts.</b> If the past matters, it must be part of the place.</li></ul>
<h2>Exercises</h2>
[[ex:Q = −6, the step costs 1, the best next value is −3, α = 0.5. The new Q?||−6 + 0.5 · (−1 − 3 + 6) = −5.]]
[[ex:Four machines, one tries something in 20% of the cases and draws all four alike. How often does it take the best known one?||80% + 5% = 85%.]]
[[ex:The goal is 8 steps away. In how many games, at least, has the news of it reached the start?||8. In each game it wanders at least one place back.]]''',
discover=r'''
<h2>The question</h2>
<p>We build a tiny diffusion machine. The “pictures” are points on a spiral, 200 of them. From pure noise, will it make new points on the spiral? Or will it only repeat the ones it has learned?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The way back:</b> at each step, guess the clean point behind the noisy one, and go a little towards it. Sixty steps.</li><li><b>Three machines:</b> one remembers the 200 points exactly, one a little blurred, one very blurred.</li><li><b>Measure two distances:</b> to the spiral (is it good?) and to the nearest learned point (is it new?).</li></ol>
[[code:a9_3||From noise to a spiral]]
<h2>Read the result carefully</h2>
<p>The noise lies 2.6 away from the spiral. After sixty steps, all three machines have found it. The exact one is the best: only 0.007 away. But look at the last column. <b>73%</b> of its points are copies of learned ones. It is excellent, and has invented nearly nothing.</p>
<p>The slightly blurred one is a little less exact, 0.034, and only 14% are copies. The very blurred one invents freely, and lands beside the spiral. Between copying and inventing nonsense lies a narrow path. Real networks find it by <b>not remembering exactly</b>. That they cannot do it is what makes them creative. But with pictures that they have seen very often, they can copy as well.</p>
<h2>Try to break it</h2>
<ul><li>Take 20 learned points instead of 200. What happens to the share of copies?</li><li>Take 5 steps instead of 60. Does one still reach the spiral?</li></ul>
<h2>Limits</h2>
<ul><li>A point has two numbers, a picture has millions. There nobody can calculate the exact way back, a network has to guess it.</li><li>That a copy is one within 0.015, we have decided ourselves.</li><li>The cliff has 48 places. For Go there are more than atoms in the universe, so one needs a network in place of the table.</li></ul>
<h2>Your own investigation</h2>
<ol><li>For one week, take a new way to school each day with the chance 1 in 6. Do you find a better one?</li><li>Invent a reward for a robot that tidies up your room. How could it get the reward without tidying up?</li><li>Let a program paint a very famous picture and an unknown one. Which one looks copied?</li></ol>''',
papers=["watkins1992","mnih2015","ho2020"],film=F("Hot and cold"),quiz="")

L["c10"]=dict(
lead="Your program needs an hour. A faster computer? More computers? First of all, find out what it is waiting for.",
data=[],
understand=r'''
<h2>Thirty centimetres of wire</h2>
<p>Grace Hopper, a pioneer of programming and an admiral, used to hand out pieces of wire in her talks. Each was about 30 centimetres long. That is how far light can go in a <b>billionth of a second</b>. A computer does several steps in this time. So even light is too slow to fetch each number from far away.</p>
<p>That is why a computer has a small quick store right next to the place where it calculates, and a large slow one further away. If it has to fetch something from far away, it waits for about a hundred steps. And so it brings the <b>neighbours</b> along at once. Whoever needs the neighbours next is quick. Whoever jumps about is slow. <b>The same calculation, only in another order.</b></p>
<h2>Many hands</h2>
<p>Ten people peel potatoes ten times as fast as one. But only one can look for the key to the kitchen, and the others stand in front of the door. If the key needs one minute of ten, then even a thousand helpers will not make the meal ten times as fast. Gene Amdahl pointed this out in 1967.</p>
<p>And helpers talk. With too many of them, they are busier with each other than with the potatoes.</p>
[[sim:cores]]
<h2>Three things people get wrong</h2>
[[mis:I know where my program is slow.||Nearly everybody guesses wrongly. Measure first.
Twice as many computers, half the time.||Only for what can be shared. What cannot be shared stays.
One should always write quick programs.||First right, then clear, then quick, and only in the few places where it counts.]]''',
master=r'''
<h2>Count the trips</h2>
[[code:c10_1||In rows or in columns]]
<p>The table lies in the store row after row. Row by row, one has to go to the slow store only for every <b>eighth</b> number. Column by column, for <b>every single one</b>. If such a trip takes a hundred times as long, this is 0.88 against 6.62 million steps, more than seven times. In small blocks, one may even go by columns without a loss.</p>
<h2>The same in C++</h2>
<p>In Python, each number is a parcel with a label. The computer opens it, reads the label, looks up what “plus” means for it, and packs a new parcel. In C++ one says beforehand that these are numbers. Then a translator, the compiler, makes a few bare steps out of it:</p>
<pre class="sq"><code>double sum = 0;
for (int i = 0; i &lt; n; i++)        // rows outside, columns inside
    for (int j = 0; j &lt; n; j++)
        sum += table[i * n + j];</code></pre>
<p>In 2020 Charles Leiserson and others multiplied two large tables. In Python it took about seven hours. In C, with the right order, many hands and all tricks of the processor, <b>less than half a second</b>. When you use NumPy, you call such programs.</p>
<h2>What cannot be shared</h2>
[[eq:\text{faster}(h)=\frac{1}{s+\frac{1-s}{h}}\ \le\ \frac1s||s: the share that only one can do. h: hands. However many there are, it never becomes faster than 1 divided by s.]]
[[code:c10_2||Do not guess, count]]
<p>The program cleans words, looks whether it knows them already, and writes a report. The search needs <b>98.4%</b> of all steps. Whoever makes the cleaning twice as fast gains 1%. Whoever replaces the list by a dictionary is <b>53 times</b> as fast. Find the one place. Leave the rest alone.</p>
<h2>What you must believe</h2>
<ul><li><b>The measured case is the real one.</b> With other data, another place may be the slow one.</li><li><b>The quick program does the same.</b> So first write tests, then make it quick.</li><li><b>Your time counts, too.</b> Ten hours of work for a program that runs once for a minute is no gain.</li></ul>
<h2>Exercises</h2>
[[ex:A quarter of the work cannot be shared. How fast can it get at most? And with 3 hands?||4 times. With 3 hands: 1 / (0.25 + 0.25) = 2 times.]]
[[ex:One place needs 80% of the time. You make it 4 times as fast. What does this bring?||1 / (0.2 + 0.2) = 2.5 times.]]
[[ex:A packet holds 16 numbers. You read only each 16th one. For how many of them does the computer have to go to the slow store?||For all of them. The neighbours are brought in vain.]]''',
discover=r'''
<h2>The question</h2>
<p>How many hands should one take? And what can go wrong if two of them reach into the same till?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Three jobs:</b> everything can be shared, 5% cannot, 20% cannot. And a fourth one, in which the hands have to talk.</li><li><b>The till:</b> two hands put in 10,000 coins each. Each one reads how much there is, adds 1 and writes it down.</li><li><b>Guess:</b> how much is in the till at the end?</li></ol>
[[code:c10_3||Many hands, one till]]
<h2>Read the result carefully</h2>
<p>With 5% that cannot be shared, 16 hands bring 9.1 times, 64 hands 15.4, and 1,024 hands only <b>19.6</b>. The limit is 20. If the hands talk, it even turns round: 22 hands are best, and with 1,024 the work takes <b>twice as long as alone</b>.</p>
<p>And in the till there are 12,507 instead of 20,000. No coin was stolen. Both hands read “100”, both add 1, both write “101”. One coin has vanished, without any message. Such a mistake is called a <b>race</b>. It is nasty, because it depends on chance: today it goes well, tomorrow it does not. If only one hand may reach in at a time, the sum is right. But then the others wait again.</p>
<h2>Try to break it</h2>
<ul><li>Let each hand count in its own till, and add up only at the end. Does one still need to wait?</li><li>Give the quick store room for 256 packets instead of 64. Does the way by columns still suffer?</li></ul>
<h2>Limits</h2>
<ul><li>We have counted steps, not seconds. On a web page, time cannot be measured honestly.</li><li>Real computers have several quick stores, and they guess what will be needed next.</li><li>Often the job grows with the number of hands. Then many hands are worth more than Amdahl’s formula says. John Gustafson pointed this out in 1988.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down for one morning how long each step takes, from waking up to leaving the house. Which one would you shorten?</li><li>Cook something with two people. Which steps cannot be shared?</li><li>Measure a program of yours with a profiler. Was the slow place where you had expected it?</li></ol>''',
papers=["amdahl1967","knuth1974","leiserson2020"],film=F("Thirty centimetres of wire"),quiz="")

L["p6"]=dict(
lead="A ruler does not mind being used. A person does. Whoever measures people changes them, and sometimes measures only himself.",
data=[],
understand=r'''
<h2>A number for a child</h2>
<p>In Paris in 1905, Alfred Binet and Théodore Simon put together small tasks for children: repeat numbers, compare lines, explain words. They wanted to find those who <b>needed help</b> at school. Binet warned that the result was not a fixed amount of something in the head. Not much later, the same kind of test was used elsewhere to sort people for life.</p>
<p>Nobody has ever seen intelligence, contentment or prejudice. One sees answers. And between an answer and a person lie three questions.</p>
<ul><li><b>Would the same come out tomorrow?</b> This is reliability.</li><li><b>Does it measure what I mean?</b> This is validity. A scale can be off by two kilos every day, very reliably.</li><li><b>What happens once it counts?</b> Then people begin to work for the number.</li></ul>
[[sim:exam]]
<h2>The best school in the country</h2>
<p>Every year lists of the best schools are printed. On top there are remarkably often <b>small</b> ones. So should one build small schools? Look at the other end of the list. There, too, are the small ones. In a small class, a few lucky or unlucky children are enough to pull the mean up or down.</p>
<p>And marks at the end say above all <b>who came in</b>. If you want to know what a school does, you have to ask what the children could do at the beginning.</p>
<h2>Three things people get wrong</h2>
[[mis:The questions fit together well, so the test measures the right thing.||They can fit together perfectly, and measure politeness instead of contentment.
What cannot be measured does not exist.||Then friendship would not exist. Some things can only be described.
With more money for good results, results get better.||The numbers do. Whether the children know more is another question.]]''',
master=r'''
<h2>Many small questions</h2>
[[eq:\alpha=\frac{k}{k-1}\Bigl(1-\frac{\sum_i\operatorname{var}(x_i)}{\operatorname{var}(\sum_i x_i)}\Bigr)||k questions. If they all listen to the same thing, the sum varies far more than the single questions together. Then alpha is close to 1.]]
[[code:p6_1||How content are you with school?]]
<p>With 2 questions alpha is 0.43, with 10 it is 0.80, with 40 it is 0.94. Chance cancels out. And see how well alpha agrees with the last column: it says how alike the answers would be <b>on another day</b>, although one has asked only once. This is Lee Cronbach’s idea of 1951.</p>
<p>But the last line is the warning. Ten questions about politeness reach the same alpha, 0.80. With contentment they have nearly nothing to do: 0.25. No formula notices this. For that, one has to talk to people, and compare with what they do.</p>
<h2>What does the school add?</h2>
[[code:p6_2||Three hundred schools]]
<p>In the list by marks, only <b>6</b> of the 30 truly best schools appear. In the list by gain it is 14. But there, 13 of the 30 are small ones, although only a quarter of all schools are small. That is chance at work. If one trusts small schools less, the agreement rises from 0.72 to 0.76, and only 5 small ones are left in the list.</p>
<p>The last line is a law of life. The 30 schools with the largest gain, +0.44, have only +0.32 a year later. Nothing has got worse there. They were good <b>and lucky</b>, and luck does not come twice.</p>
<h2>What you must believe</h2>
<ul><li><b>The question means the same to all.</b> In another language or another country, this is often not true.</li><li><b>People answer honestly.</b> If much depends on it, they answer cleverly.</li><li><b>The children did not come by choice.</b> If keen parents choose a school, part of its “gain” belongs to the parents.</li></ul>
<h2>Exercises</h2>
[[ex:Four questions, each with the variance 1. The sum has the variance 10. What is alpha?||4/3 · (1 − 4/10) = 0.8.]]
[[ex:Four questions that have nothing in common, each with the variance 1. What is alpha?||The sum has the variance 4, so 4/3 · (1 − 1) = 0.]]
[[ex:A school has marks of 70 at the beginning and 80 at the end, another one 85 and 88. Which one is better on the list, and which one adds more?||The second one is better on the list. The first one adds 10 instead of 3, before one has asked about luck.]]''',
discover=r'''
<h2>The question</h2>
<p>From now on teachers get money if the tests turn out well. Each has 10 hours. They can teach the subject, or train the kind of questions that appear in the test. What happens?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>A teacher cares</b> about both: what the children can do, and the money. How strongly, we turn step by step.</li><li><b>Tricks help in the test,</b> but not in life.</li><li><b>Guess:</b> what happens to the result in the test, and what to the knowledge?</li></ol>
[[code:p6_3||When the number counts]]
<h2>Read the result carefully</h2>
<p>From top to bottom, the results rise from 1.58 to <b>4.11</b>. In the same lines, what the children can do falls from 3.16 to <b>1.22</b>. Whoever looks only at the test sees a success that gets larger each year.</p>
<p>In the lower line there are 2,000 schools. Before, test and skill agreed with 0.89. After, only with <b>0.58</b>. The test has become worse <b>because</b> it was important. The psychologist Donald Campbell wrote this down in the 1970s: the more a number is used for decisions about people, the more it invites cheating, and the more it spoils what it was meant to watch.</p>
<p>What helps? Several numbers instead of one. Tests that nobody can train for. Now and then a look into the classroom. And a decision about a single person never by one number alone.</p>
<h2>Try to break it</h2>
<ul><li>Let the test change its kind of questions each year, so that tricks are worth only half. Which hours do teachers choose now?</li><li>Double the number of pupils in small schools. What becomes of the list by marks?</li></ul>
<h2>Limits</h2>
<ul><li>All pupils, schools and teachers here are invented. How strongly real teachers react, one has to examine.</li><li>We know the truth about each school, because we made it. In life nobody does.</li><li>What a school gives a child cannot be put into one number: courage, friends, a place where it is warm.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write five questions that are to measure how brave somebody is. Ask three friends what they thought of when answering.</li><li>Which number are you measured by at school? What do you do for the number that you would not do otherwise?</li><li>Find a list of the best towns or universities. Who chose the weights, and what happens if you change them?</li></ol>''',
papers=["cronbach1951","kane2002","campbell1979"],film=F("A number for a child"),quiz="")
