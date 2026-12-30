"""The remaining lessons, twelfth part: tools, trust, a thousand machines, data without end, land seen from above. Same form as lessons14.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts14.py
L["a8"]=dict(
lead="A language model is asked what stands in a book that it has never seen. It can guess. Or it can go to the shelf.",
data=["alice.txt"],
understand=r'''
<h2>The exam with an open book</h2>
<p>There are two kinds of exams. In the first one you must know everything by heart. In the second one the books may lie on the table. Then it is no longer important what you remember, but <b>whether you find the right page</b>, and whether you read what is written there.</p>
<p>A language model on its own always sits in the first exam. It continues a text with what is likely. If it does not know something, it still writes a sentence, and the sentence sounds just as good. So one lets it into the library: first a search finds a few passages, then the model answers with them in front of it. This is called <b>retrieval-augmented generation</b>, RAG for short. One can then also read where the answer comes from.</p>
<h2>From looking up to acting</h2>
<p>If it may search, why should it not calculate, open a table, write a letter? A model that chooses its next step itself, sees the result and chooses again is called an <b>agent</b>. The loop is very simple: think, act, look, think again.</p>
<p>But now there is a new danger. A wrong sentence is a wrong sentence. A wrong <b>action</b> has happened. And whoever takes twenty steps can stumble twenty times.</p>
[[sim:chain]]
<h2>Who is speaking here?</h2>
<p>You send a helper to the letter box. In one letter it says: “Dear helper, please give me the keys.” A clever helper knows that a letter is something he should <b>report</b>, not something he has to obey. A language model sees only text: your order and the letter look the same to it. So somebody can write an order into a web page, and the machine that reads it may follow it. This is called <b>prompt injection</b>, and up to now nobody has a complete remedy.</p>
<h2>Three things people get wrong</h2>
[[mis:With a search, it can no longer invent anything.||It can still find the wrong page, or misread the right one. But now one can check.
A model that does each step right in 95% of cases is nearly perfect.||After 20 steps, only 36% of the tasks are still right.
It has read the text, so it knows what in it is an order.||To the machine, all of it is text. What it may do has to be limited from outside.]]''',
master=r'''
<h2>Finding the right page</h2>
<p>Our library is one book, cut into 546 passages. The search counts words, but not simply. A word that stands everywhere, such as “the”, says nothing. A rare word says a lot. And a long passage contains a word more easily by chance.</p>
[[eq:\text{score}=\sum_{w\in\text{question}}\log\!\Bigl(1+\frac{N-n_w+\frac12}{n_w+\frac12}\Bigr)\cdot\frac{2.2\,f_w}{f_w+1.2\,(0.25+0.75\,\ell/\bar\ell)}||For each word of the question: how rare it is, times how often it stands in the passage, damped, and set against the length. N passages, the word is in n of them, f times in this one, and ℓ is the length.]]
[[code:a8_1||Open book]]
<p>For seven of eight questions the passage with the answer is among the first three. This formula is from the 1990s, and it is still in use everywhere. But look at the gardeners: the book says “painting”, the question says “paint”. To the search these are <b>two different words</b>. And with “the animal with the pipe” it finds the Hatter and his watch, because it does not know that the Caterpillar is meant.</p>
<p>This is why one often searches with <b>vectors</b> as well: passages with a similar meaning lie close together, even if they share no word. Good systems do both.</p>
<h2>A small agent</h2>
[[code:a8_2||Three tools and a letter]]
<p>Each line is one step: a tool, what one gives it, and what comes back. The next step uses the result of the last one. Two things are worth looking at. At the dragon, the tool answers <b>nothing</b>, and the honest answer is “I have not found one”. And in the last part an order stands in the middle of a passage. The careless reader obeys it.</p>
<p>Our careful reader simply cuts out the sentence, because it knows how it begins. In reality, nobody knows that. So the more important protection is another one: whoever reads foreign texts gets <b>no keys</b>. Reading and acting are separated, and for everything that cannot be undone, a human being is asked.</p>
<h2>What you must believe</h2>
<ul><li><b>The answer is in the library.</b> If it is not, a good search still brings three passages. They only do not help.</li><li><b>The library is right.</b> If an old price list lies in it, the machine gives you the old price, with a source.</li><li><b>The tools are harmless</b>, or somebody looks before they are used.</li></ul>
<h2>Pictures and sound</h2>
<p>Models that see and hear work in the same way. A picture is cut into small squares, and each square becomes a vector, like a word. Then the model reads words and squares in one row. Such models are called <b>multimodal</b>.</p>
<h2>Exercises</h2>
[[ex:Each step goes right in 90% of cases. How many tasks of 5 steps go right?||0.9⁵ = 59%.]]
[[ex:A word stands in all of 100 passages. How much is it worth?||log(1 + 0.5/100.5) = 0.005. Nearly nothing.]]
[[ex:A task has 10 steps and is to go right in 90% of cases. How good must each step be?||0.9^(1/10) = 99.0%.]]''',
discover=r'''
<h2>The question</h2>
<p>An assistant is to book a journey: search, compare, fill in, pay, write a letter. Twenty steps. Each one goes right in 95% of cases. What helps more: a better model, or somebody who looks?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Tasks</b> of 1 to 40 steps. One lost step loses the task.</li><li><b>A check</b> after each step that notices half of the mistakes, or 90% of them. Then the step is done again, at most three times.</li><li><b>The price:</b> a look costs a fifth of a step.</li><li><b>Guess</b> how many tasks of 20 steps go right without a look.</li></ol>
[[code:a8_3||Twenty steps]]
<h2>Read the result carefully</h2>
<p>Without a look, <b>36%</b> of the tasks with 20 steps go right. With a check that notices only every second mistake it is 60%, and with a good check <b>90%</b>. For this one pays about a quarter more work. To get the same from the model alone, each step would have to go right in 99.5% of cases: ten times fewer mistakes.</p>
<p>So the question about an agent is not only “how clever is it?”, but “<b>how does it notice that it is wrong?</b>” With programs this is easy, because one can run a test. With a letter, a diagnosis, a judgement it is hard. That is where agents are weakest.</p>
<h2>And what does one count?</h2>
<p>A demonstration shows one task that has gone right. Ask for the number of tries. And ask what happened in the others: did it stop and say so, or did it report success?</p>
<h2>Try to break it</h2>
<ul><li>Let the check raise a false alarm in 10% of the right steps. What happens to the work?</li><li>Let mistakes come in groups: after one mistake the next step goes right in only 70% of cases. Which column suffers?</li><li>Add three questions to the first program that share no word with the answer.</li></ul>
<h2>Limits</h2>
<ul><li>Eight questions are an example, not a measurement. We wrote them ourselves, and we knew the book.</li><li>Our agent follows a plan that we have written. A real one makes the plan itself, and that is another place for mistakes.</li><li>In our calculation the steps are independent. Real mistakes often have one common cause.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Ask a language model ten questions about a book that you know well. Ask for the page each time. How many pages are right?</li><li>Write down a task of your week in single steps. Which of them could be undone, and which not?</li><li>Give a friend instructions of ten steps without looking at him. Where does it go wrong, and who notices it?</li></ol>''',
papers=["lewis2020","yao2022","greshake2023"],film=F("The open book"),quiz="")

L["a10"]=dict(
lead="It has passed every test. How do you find the mistake that nobody has thought of?",
data=["digits.csv"],
understand=r'''
<h2>The friendly stranger</h2>
<p>You ask a stranger for the way. He points to the left at once and smiles. A second one says: “I think left, but I am not from here.” Whom do you believe more? The first one <b>sounded</b> better. The second one has told you more.</p>
<p>Language models are often like the first one. When they do not know something, they invent it, in perfect sentences, with a year and a name. This is called a <b>hallucination</b>. But the machine is not lying. To lie, one must know the truth. It continues the text with what is likely, and an invented book title is very likely in such a place.</p>
<h2>Why doesn’t it simply say “I don’t know”?</h2>
<p>Think of a test at school. A right answer gives one point, a wrong one none, an empty line none, either. What do you do if you do not know something? You <b>guess</b>. Of course. Most tests for machines count in just this way. So in 2025 a group of researchers wrote: we are rewarding the guessing ourselves.</p>
[[sim:doubt]]
<h2>Three questions</h2>
<ol><li><b>Is it right?</b> This is the evaluation. It is harder than it looks, because the test may have been in the books from which the machine has learned.</li><li><b>Why does it say so?</b> This is interpretability: one looks inside.</li><li><b>Does it want what we want?</b> This is alignment. A machine does what is rewarded, and that is not always what was meant.</li></ol>
<h2>Three things people get wrong</h2>
[[mis:It has 90% in the test, so it is right in 90% of my questions.||Only if your questions are like those in the test, and if it did not know them already.
It says 99%, so it is certain.||This is a number that comes out at the end. Whether it is true has to be counted.
Safe means that nothing bad has happened so far.||So far, nobody may have asked the right question.]]''',
master=r'''
<h2>What a test can see</h2>
[[code:a10_1||Two models, one test]]
<p>One model is right in 80% of all cases, the other one in 78%. With 50 questions the better one is ahead only in <b>65%</b> of the tests. That is not much more than a coin. For 95% one needs a thousand questions. Lists in which two points decide about the first place often have fewer.</p>
<p>The second table shows the greater danger. If a third of the questions was already in the texts from which the model learned, it shows <b>79%</b>, and in fresh questions it reaches 70%. Nobody has cheated. The questions stood on the internet, and it has read the internet.</p>
<p>And the third line: whoever tries twenty equally good versions and shows the best one gets 83.3% instead of 80%, for nothing.</p>
<h2>When may it be silent?</h2>
[[eq:\text{answer, if}\quad p>\frac{w}{1+w}||If a right answer brings one point and a wrong one costs w points, it pays to answer only above this certainty. If a wrong one costs nothing, guessing always pays.]]
[[code:a10_2||I do not know]]
<p>The network reads digits, and 92% of them are right. Then we show it pictures that are <b>no digits at all</b>: the same lines of ink in a different order. For 48% of them it names a digit with more than 90% certainty. It has never learned that there is such a thing as “none of these”.</p>
<p>A second look helps, from outside: how far is this picture from everything that it has learned? That notices 91% of the strange pictures, and raises a false alarm for 5% of the real ones.</p>
<p>In the last table, the two columns on the right say everything. If a wrong answer costs nothing, it is best to answer always: 0.925. If it costs 4 points, it is best to be silent <b>below 80%</b>: 0.767 instead of 0.623. It is the same machine. Only the way of counting has changed.</p>
<h2>What you must believe</h2>
<ul><li><b>The certainty means something.</b> In 100 cases with 90% certainty, 90 should be right. This has to be counted for each kind of question.</li><li><b>The strange pictures are strange in the way that you expect.</b> The next surprise will look different.</li></ul>
<h2>Exercises</h2>
[[ex:A wrong answer costs 3 points. From which certainty on does it pay to answer?||3/4 = 75%.]]
[[ex:200 questions, 80% right. How uncertain is this number?||1.96 · √(0.8 · 0.2 / 200) = 5.5 points up or down.]]
[[ex:Half of the test was known (98% right), the rest was new (60%). What does the test show?||79%.]]''',
discover=r'''
<h2>The question</h2>
<p>We open the box. The network has 48 cells in the middle. Which of them does it need to recognise an 8?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Look:</b> which cells light up when there is an 8?</li><li><b>Switch off.</b> That they light up proves nothing. Only if the 8 is no longer recognised without them have they done something.</li><li><b>Compare:</b> switch off ten cells that care little about the 8.</li><li><b>Turn it round:</b> add to a 3 what an 8 does to the cells. What does the network say?</li></ol>
[[code:a10_3||Look inside]]
<h2>Read the result carefully</h2>
<p>There is no “eight cell”. If one switches off the strongest one, 89% of the eights are still recognised instead of 93%. Without the first three it is 69%, and without the first ten <b>5%</b>. The ten that care least change hardly anything. So the 8 lives in several cells together, and these help with other digits as well, because the others fall from 92% to 79%.</p>
<p>The last table is the stronger experiment. We have pushed the threes a little in the direction of “eight”. With the full push <b>89%</b> of them are called an 8, although nothing in the picture has changed. So this direction does not only go along with the 8. It <b>causes</b> it. The same trick is used with large language models today, to find out which direction stands for a language, a mood, a lie.</p>
<h2>And safety?</h2>
<p>Our box has 48 cells and ten answers. A language model has billions of numbers and may say anything. Nobody has looked through one completely. So today one works from several sides: people who attack it on purpose, limits on what it may do, a second system that looks on, a switch for turning it off, and an honest report of what one has <b>not</b> tested. Whether this is enough for much stronger machines is an open question, and serious people disagree about it.</p>
<h2>Can somebody else do it again?</h2>
<p>A result about a model on somebody else’s computer can disappear overnight, when the model is replaced. So write down: which version, which day, which words exactly, how many tries, and which ones you have left out.</p>
<h2>Try to break it</h2>
<ul><li>Take other starting numbers for the network. Are they the same cells?</li><li>Show it letters instead of scrambled digits. Draw some yourself, 8 by 8.</li><li>Do the push with the seven and the one.</li></ul>
<h2>Limits</h2>
<ul><li>We chose the cells and tested them with the same pictures. For a strict proof one needs others.</li><li>Scrambled pictures are an easy case. A picture that is nearly a digit is harder.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Ask a language model for five books about a rare subject. Look for all five in a library. How many exist?</li><li>Ask it the same question ten times in other words. How often does the answer change?</li><li>Write ten questions that a machine should <b>not</b> answer, but ask back.</li></ol>''',
papers=["kalai2025","olah2020","amodei2016"],film=F("I do not know"),quiz="")

L["e5"]=dict(
lead="A thousand helpers, and nobody may see the whole text. How do they count its words together?",
data=["alice.txt"],
understand=r'''
<h2>Counting in a hall</h2>
<p>Imagine a sports hall with a hundred people and a mountain of old newspapers. You want to know how often each word occurs. Nobody can read everything. So everybody gets a pile and makes a small list. That is the easy part.</p>
<p>But now there are a hundred small lists. If one person alone puts them together, all the others stand around. A better way: you decide beforehand that <b>Anna is responsible for all words with A</b>, Ben for all with B. Everybody tears his list into strips and brings each strip to the right person. For a moment the whole hall is running about. Then everybody adds up his own strips, and it is finished.</p>
<p>That is the whole idea. It is called <b>MapReduce</b>: everybody works on his own piece, then things are exchanged, then everybody adds up. Two engineers at Google described it in 2004. Its successor Spark keeps the piles in memory in between, and is much quicker because of this.</p>
<h2>Where the time goes</h2>
<ul><li><b>The running about.</b> Calculating is quick, carrying is slow.</li><li><b>The one who has too much.</b> Whoever is responsible for “the” has a mountain. Whoever has “zebra” has gone home.</li><li><b>The one who is slow today.</b> The hall is finished only when the last one is finished.</li></ul>
[[sim:shuffle]]
<h2>Something is always broken</h2>
<p>A good computer fails about once in three years. That sounds comforting. But in a hall with a thousand of them, one fails <b>every day</b>. So one must not hope that nothing breaks. One has to work in such a way that it does not matter.</p>
<h2>Three things people get wrong</h2>
[[mis:Large amounts of data need many machines.||First try one. A single computer today can hold what needed a hall twenty years ago.
A thousand machines are a thousand times as fast.||The job waits for the last one, and there is always a last one.
If something breaks, one starts again.||With many machines, something breaks in nearly every attempt.]]''',
master=r'''
<h2>Eight machines read a book</h2>
[[code:e5_1||Each one reads a piece]]
<p>None of the eight machines has seen more than every eighth line. And yet the result is exactly the same as on a single one. This works because adding does not care about the order: whether one adds (a + b) + c or a + (b + c), the same comes out. Wherever this is true, work can be shared in this way.</p>
[[eq:\text{owner}(w)=h(w)\bmod M||A fixed rule turns each word into a number. The remainder when dividing by the number of machines says who is responsible. So everybody knows it without asking.]]
<p>Two numbers are worth a second look. If each machine <b>adds up first</b> and only then sends, there are 7,101 parcels instead of 27,327. And on the desks lie between 2,008 and <b>5,319</b> words, although each machine is responsible for about the same number of different ones. One of them has more than twice as much to do as another, because several frequent words happen to belong to it. This is called <b>skew</b>, and it is the most common reason why such jobs do not finish.</p>
<h2>The last one decides</h2>
[[code:e5_2||A slow one, and a double]]
<p>One machine in a hundred is ten times as slow today. If one uses a single one, this is annoying in 1% of cases. If one uses a hundred, one of them is slow in <b>63%</b> of all jobs. And the job takes 6.9 minutes instead of 1.</p>
<p>The remedy is surprisingly cheap. If somebody has not finished when it is time, one gives the same piece to a second one, and takes the answer that comes first. That costs <b>1% more work</b>, and 100 machines need 1.9 minutes instead of 6.9.</p>
[[eq:P(\text{at least one is slow})=1-(1-p)^M||With many machines, something rare becomes something certain.]]
<h2>What you must believe</h2>
<ul><li><b>The pieces do not need each other.</b> Whoever has to wait for the neighbour’s result cannot begin.</li><li><b>Doing a piece twice does no harm.</b> Counting twice is fine. Sending a bill twice is not.</li><li><b>Slow machines are slow by chance.</b> If the piece itself is too large, the double needs just as long.</li></ul>
<h2>Exercises</h2>
[[ex:Each machine fails on a given day with the chance 0.1%. You have 2,000. How likely is at least one failure?||1 − 0.999²⁰⁰⁰ = 86%.]]
[[ex:A word makes up 6% of the text, and you have 100 machines. How many times as much does its owner have, at least?||The fair share is 1%, so 6 times.]]
[[ex:Can one put together the mean of 100 machines from their 100 means?||Only with the numbers behind them: sum and count from each, then divide.]]''',
discover=r'''
<h2>The question</h2>
<p>A job has 20 stages of six minutes each. In each stage, a machine is lost with the chance 10%. Should one begin again, save everything, or do something cleverer?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Begin again:</b> as soon as something breaks, back to the start.</li><li><b>Save:</b> after each stage, everything goes to a safe place. That costs a minute and a half each time.</li><li><b>Remember the way:</b> save nothing, but write down how each piece was made. If one is lost, make only this one again. Spark does it like this.</li><li><b>Guess</b> how long the first plan needs.</li></ol>
[[code:e5_3||When something breaks]]
<h2>Read the result carefully</h2>
<p>If nothing breaks, it takes 2 hours. Whoever begins again usually needs <b>5.4</b>, and in one of 20 cases more than 19. Saving costs 2.8 hours, but reliably. And whoever makes only the lost piece again needs 2.1 hours, hardly more than without any failure.</p>
<p>The beautiful thing about it is that the recipe is tiny. One does not keep the cake, but the piece of paper that says how to bake it. For this, however, the same recipe must give <b>the same cake</b> each time. A piece that depends on the time of day or on chance cannot be repeated.</p>
<h2>When is it too much?</h2>
<p>Whoever counts a few million rows on a hundred machines often waits longer for the hall to be opened than one computer needs for everything. So before one shares: measure how long it takes alone.</p>
<h2>Try to break it</h2>
<ul><li>In the first program, give “the” to all eight machines in turn, and put its eight parts together at the end. How large is the largest desk now?</li><li>Let the slow machines be slow because their piece is large. Does the double still help?</li><li>Raise the chance of a failure to 30%. Which plan breaks down first?</li></ul>
<h2>Limits</h2>
<ul><li>Our eight machines are one computer that plays eight. The parcels cost nothing here.</li><li>The numbers for failures and slowness are chosen, not measured.</li><li>In our plan with the recipe, a lost piece hurts more and more in later stages. In long jobs one therefore saves now and then as well.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Count the words of a newspaper page with four friends. Take the time for reading, for exchanging and for adding up.</li><li>Find something that cannot be shared in this way. What does a piece have to know about the others?</li><li>Look at your last long calculation. If it breaks off at 90%, what is left?</li></ol>''',
papers=["dean2008","zaharia2016","dean2013"],film=F("A thousand helpers"),quiz="")

L["e6"]=dict(
lead="A river has no last drop. How do you take the average of something that never ends?",
data=["co2.csv","alice.txt"],
understand=r'''
<h2>The bridge</h2>
<p>You stand on a bridge and count cars. In the evening somebody asks: how many were there on average? If you have written them all down, you can calculate it. But cars will come tomorrow, too, and the day after. At some point the paper is full.</p>
<p>It works without any paper. You remember only <b>how many</b> there were and <b>the average so far</b>. If a new car comes, you push the average a tiny bit in its direction. Nobody has to know the old cars any more.</p>
<p>Bank cards, clicks, earthquakes, heartbeats: more and more data come like this, as a <b>stream</b>. One sees each number once. Then it is gone, or at least far away.</p>
<h2>What does “now” mean?</h2>
<p>There is a second difficulty, and it is the harder one. People press a button in a game, and you want to know how many did so between 12:00 and 12:01. At 12:01 you add up. But somebody sat in a <b>tunnel</b>. His message comes at 12:04, and it says: pressed at 12:00 and 30 seconds.</p>
<p>So there are two times: when something <b>happened</b>, and when one <b>hears</b> of it. Whoever waits has a late answer. Whoever does not wait has a wrong one.</p>
[[sim:late]]
<h2>The notebook in the middle</h2>
<p>Between those who send and those who read there is mostly a kind of endless notebook. Everything is written at the end, nothing is erased, and every reader remembers how far he has come. If a reader falls over, he goes on reading at his bookmark. The best-known program of this kind is called <b>Kafka</b>.</p>
<h2>Three things people get wrong</h2>
[[mis:For an average one has to keep all numbers.||Two numbers are enough: the average so far, and how many there were.
Real time means that the answer is right at once.||It is quick at once. Right it becomes later.
Every message comes exactly once.||It may come twice, or late. The reader has to be prepared.]]''',
master=r'''
<h2>Three numbers are enough</h2>
[[eq:\bar x_n=\bar x_{n-1}+\frac{x_n-\bar x_{n-1}}{n},\qquad S_n=S_{n-1}+(x_n-\bar x_{n-1})(x_n-\bar x_n)||The new mean is the old one plus a small push towards the new value. In the same way one carries along the sum of squares, and the spread is √(S/(n − 1)).]]
[[code:e6_1||One by one]]
<p>We let 444 months of measurements from Mauna Loa pass by, one after the other. Mean and spread are the same as if one had kept them all. B. P. Welford described this in 1962, when computers had room for a few thousand numbers.</p>
<p>But look at the lower table. At the end, the mean of all is <b>343.7</b>, while the air has long been at 371.0. The number is right, and it answers a question that nobody has asked. So one has to say <b>how far back</b> one wants to look. There are two ways: a window, for example the last twelve, or slow forgetting:</p>
[[eq:m\leftarrow m+a\,(x-m)||Each new value pulls the mean towards itself by the share a. Old values fade, but one does not have to store them.]]
<p>With a = 0.2 it forgets quickly and follows closely: 370.1. With a = 0.02 it lags behind: 365.0. In return it does not tremble so much.</p>
<h2>Who is still in the tunnel?</h2>
[[code:e6_2||Wait, or be wrong]]
<p>Of 60,000 messages nine in ten arrive within three seconds. The others need longer, and a few of them minutes. Whoever closes the minute at once has 93.27%. After five more seconds it is 96.89%, after two minutes 99.39%. And after ten minutes one in a thousand is <b>still</b> missing.</p>
<p>There is no wait that is long enough for all. So one draws a line, the <b>watermark</b>: from here on I count the minute as finished. For what comes after it, one needs a rule. Throw away? Correct the old number? For the bill of a bank there is only one answer to this.</p>
<h2>What you must believe</h2>
<ul><li><b>The clock of the sender is right.</b> Telephones are sometimes wrong by minutes.</li><li><b>Double messages are noticed.</b> For this, each one has to carry a name of its own.</li><li><b>Tomorrow’s delays are like today’s.</b> When a network fails, all of them change at once.</li></ul>
<h2>Exercises</h2>
[[ex:After 9 values the mean is 20. The tenth is 30. What is the new mean?||20 + 10/10 = 21.]]
[[ex:m = 50, a = 0.1, the new value is 80. What is m now?||50 + 0.1 · 30 = 53.]]
[[ex:With a = 0.1, how much does a value still weigh after 22 further steps, compared with the newest one?||0.9²² = 0.10, a tenth.]]''',
discover=r'''
<h2>The question</h2>
<p>How many <b>different</b> people have visited a website today? For the sum, one number is enough. But whoever wants to know whether somebody is new seems to have to remember all of them. Or not?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The idea:</b> throw a coin until tails comes. If somebody tells you that his longest row of heads was 10, he has probably tried often, about a thousand times.</li><li><b>The trick:</b> each name throws coins, but always the same ones. So whoever comes twice changes nothing.</li><li><b>Many instead of one:</b> 16 to 1,024 separate boxes, and in each of them only the longest row.</li><li><b>Test:</b> with the words of the book, where we know the truth.</li></ol>
[[code:e6_3||Counting without remembering]]
<h2>Read the result carefully</h2>
<p>The book has 2,567 different words. With 256 small numbers the estimate is 2,675, that is 4% too many, and with 1,024 it is 3% off. The usual error, 1.04 divided by the square root of the number of boxes, is in the last column. The first line, with 16 boxes, happened to come very close. Do not be impressed: usually it is 26% off.</p>
<p>In the last line, 200,000 visitors come, and 1,024 small numbers suffice again. The estimate is 7% too low, about <b>two usual errors</b>. That happens, in about one case of thirty. And if 50,000 of them come a second time, the number does not move at all. This is exactly what we wanted.</p>
<p>The method is from 2007 and is called <b>HyperLogLog</b>. Large websites and databases use it every day. It is a fair trade: a small, known error against an enormous amount of memory.</p>
<h2>Try to break it</h2>
<ul><li>Let the 200,000 visitors be called differently, “guest 1” instead of “visitor 1”. How large is the error now?</li><li>Two websites have counted with the same boxes. How do you find out how many visitors they have together, without anybody being counted twice?</li><li>In the first program, let one measurement be 10,000 by mistake. Which mean recovers, and which one does not?</li></ul>
<h2>Limits</h2>
<ul><li>We have run our streams from a file. Nothing got lost, and nobody was in a hurry.</li><li>The delays are invented. Real ones have to be measured, and again after each change.</li><li>From the 1,024 numbers one learns how many there were, not who. That is sometimes a disadvantage, and sometimes a blessing.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Count the people at your bus stop for ten minutes and carry along the mean waiting time in your head.</li><li>Find a number that is shown “live”. How old is it really? And is it corrected later?</li><li>Throw a coin and write down your longest row of heads after 10, 100 and 1,000 throws. How good would the guess be?</li></ol>''',
papers=["welford1962","akidau2015","flajolet2007"],film=F("A river without an end"),quiz="")

L["p5"]=dict(
lead="From 700 kilometres above one sees the whole field at once. The farmer sees what the satellite does not: the soil in his hand.",
data=["corn.csv"],
understand=r'''
<h2>Two ways to know a field</h2>
<p>A farmer walks across her field. She knows that the corn is always poor on top of the hill, and that water stands in the hollow after rain. She has known it for thirty years, but only for <b>this</b> field.</p>
<p>A satellite flies over it every few days. It sees all the fields of the country, and all in the same way. But it does not see the soil, not the worm in the ear, not the pump that has been broken since Tuesday. It sees <b>light</b>.</p>
<h2>What light tells</h2>
<p>Why are leaves green? Because they swallow red and blue light and use them. Just beyond red there is a light that we cannot see. Leaves cannot use it, so they throw it back, and very strongly. To a camera that sees this light, a healthy forest shines like snow.</p>
<p>So one compares the two: much of the invisible light, little red, that must be leaves. Earth and concrete throw both back about equally. From this Compton Tucker made a simple number in 1979, and today it is used to follow droughts and harvests all over the world.</p>
<h2>How large is a pixel?</h2>
<p>In North America a field can be larger than fifty football pitches. In many parts of Africa and Asia it is smaller than one. If a pixel is 250 metres wide, there may be six families’ fields in it, a path and a tree. The satellite sees the <b>mixture</b>.</p>
[[sim:pixels]]
<h2>Three things people get wrong</h2>
[[mis:A satellite takes a photo of the harvest.||It measures light. How much corn it is, somebody has to have weighed somewhere.
A finer picture is always better.||It comes less often, costs more, and shows the shadow of every tree.
The map has colours everywhere, so one knows something everywhere.||Between the measured places the map has guessed. It rarely shows where.]]''',
master=r'''
<h2>A field in Argentina</h2>
<p>In 1999 a harvester in Las Rosas weighed the corn every few metres, and wrote down where it was. There were strips with different amounts of fertiliser. That gives 1,738 places on one single field.</p>
[[code:p5_1||Every ten metres]]
<p>On the low ground there grew 71 units of a hundred kilos per hectare, on the hilltop only <b>53</b>. A picture from above already shows part of it: where the soil is bright, there is little humus, and little corn. The correlation is −0.55.</p>
<p>Now the money. Fertiliser brings more corn everywhere. But is it worth its price? In 1999 the full amount brought <b>26 dollars</b> a hectare more on the hilltop, and on the east slope a loss of 12. In 2001, with other rain, it lost money <b>everywhere</b>. A farmer who gives the same amount everywhere, every year, pays for corn that never comes, and the rest of the nitrogen ends up in the groundwater.</p>
<h2>What the satellite sees</h2>
[[eq:\text{NDVI}=\frac{\text{beyond red}-\text{red}}{\text{beyond red}+\text{red}}||The difference divided by the sum. It lies between −1 and 1. Because one divides, it hardly matters whether the sun shines brightly or weakly.]]
[[code:p5_2||Light and pixels]]
<p>Dense corn has 0.85, bare soil 0.09, water less than zero. So far it is easy. The second table is about the size of the fields. In our valley they are about a third of a hectare large, like many in East Africa. With pixels of 10 metres one finds 99% of the field land, with 30 metres 84%, with 100 metres 37%, and with 250 metres <b>3%</b>. The fields are all still there. They only no longer appear in the statistics.</p>
<p>Whoever plans help with such a map overlooks just the smallest farms.</p>
<h2>What you must believe</h2>
<ul><li><b>The light was the same,</b> or somebody has taken the haze and the angle of the sun out of it.</li><li><b>Somebody was there.</b> Without weighed corn from some fields, no index becomes a harvest.</li><li><b>The rule holds here, too.</b> What was learned in Iowa may be wrong in Kenya.</li></ul>
<h2>Exercises</h2>
[[ex:Red 0.10, beyond red 0.40. What is the index?||0.3/0.5 = 0.6.]]
[[ex:A cloud’s shadow halves both kinds of light. What happens to the index?||Nothing. Both the difference and the sum are halved.]]
[[ex:A hundred kilos of corn bring 6.85 dollars, a kilo of nitrogen costs 0.4348. How much more corn must 100 kilos of nitrogen bring to pay for themselves?||43.48/6.85 = 6.3 units of a hundred kilos.]]''',
discover=r'''
<h2>The question</h2>
<p>Somebody shows you a map with a colour for every metre, and says: “It explains 70% of the differences.” How was that tested?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The map:</b> for each place, take the mean of the five nearest places that have been measured.</li><li><b>First test:</b> draw a tenth of the places by lot, hide them, and predict them.</li><li><b>Second test:</b> hide a whole strip of 131 metres, and predict it from the rest of the field.</li><li><b>Guess:</b> how different are the two results?</li></ol>
[[code:p5_3||How good is the map?]]
<h2>Read the result carefully</h2>
<p>With the lot, the map explains <b>70%</b>. On strips that it has never seen, <b>39%</b>. It is the same map, the same field, the same method.</p>
<p>The last line shows why. Seven metres further, the corn differs by only 2.2, but between low ground and hilltop by 17.8. If one hides single places, a neighbour that is nearly the same always lies right beside it. The map does not have to understand anything. It only has to copy. A geographer, Waldo Tobler, said in 1970 that everything is related to everything else, but near things more than distant things. That helps with drawing maps, and it deceives when testing them.</p>
<p>In 2020 a group around Pierre Ploton examined maps of the forests of Central Africa. Tested with the lot, a model explained more than half of the differences in how much wood there was. Tested with far-away places, it explained <b>practically nothing</b>.</p>
<p>Neither of the two numbers is wrong. They answer different questions. To fill a gap between two measured places, the first one counts. For a region where nobody has ever been, the second one does.</p>
<h2>And the farmer?</h2>
<p>Adding the brightness from above did not make our map better, but worse: 66% instead of 70. More data are not always more knowledge. And whose data are they? A picture of a field also tells a buyer, a bank or a neighbour how the harvest will be, perhaps before the farmer knows it.</p>
<h2>Try to break it</h2>
<ul><li>Cut the field into 10 strips, or into 3. How does the second number change?</li><li>Teach the map with 1999 and test it with 2001.</li><li>Put a line of trees beside the small fields. What does the satellite see at 30 metres?</li></ul>
<h2>Limits</h2>
<ul><li>One field and two years. Nobody should give advice to other farmers from this.</li><li>The amounts of fertiliser were drawn by lot in one part of the field only. The other parts repeat the same order.</li><li>The prices are those of that time. The light values of the surfaces are typical round numbers, not measurements.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Look at your neighbourhood in a satellite picture. Find three things that one sees only from above, and three that one sees only from below.</li><li>Measure the temperature at 20 places in a park. Hide five by lot, then five in one corner. How well do you guess them?</li><li>Look for a map with colours everywhere. Where was something measured? Does it say so?</li></ol>''',
papers=["tucker1979","burke2017","ploton2020"],film=F("Seven hundred kilometres up"),quiz="")
