"""The remaining lessons, fourteenth part: writing, objects, pipelines, failure, genes. Same form as lessons16.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts16.py
L["r12"]=dict(
lead="You have worked for two years and found something. Now a tired stranger has ten minutes. What does he read?",
data=[],
understand=r'''
<h2>The way through the wood</h2>
<p>You know the wood. You have walked in it for two years, you know every tree. Now you send somebody a description of the way. You write: “At the old oak, turn left.” But which one is the old oak? <b>You</b> know it. He stands in front of forty trees.</p>
<p>So it is with bad papers. Mostly nothing in them is wrong. They were only written by somebody who has forgotten what it was like not to know it yet.</p>
<h2>Something known, then something new</h2>
<p>A reader holds a sentence in his head until he knows <b>what happens in it</b>. If the verb only comes after twenty words, he has to carry twenty words. And if every sentence begins with something unknown, he has nothing to hang it on. George Gopen and Judith Swan described this in 1990: begin with what the reader already knows, and put the new thing <b>at the end</b>. The next sentence can then begin with it. So a chain comes into being, and nobody gets lost.</p>
<h2>Who decides?</h2>
<p>Before a paper appears, two or three others from the same field read it. They say what is missing, and whether it is good enough. This is called peer review. It finds many mistakes. But how reliable is it, if only a few of many papers may be accepted?</p>
[[sim:panel]]
<h2>Three things people get wrong</h2>
[[mis:Difficult writing shows that the matter is difficult.||Often it only shows that nobody has read it once more. The matter is difficult enough.
Rejected means bad.||In an experiment, a second committee accepted half of the papers differently.
Peer review proves that it is true.||Reviewers read a text. They mostly do not see the data, and they repeat nothing.]]''',
master=r'''
<h2>Two versions</h2>
[[code:r12_1||How long until the verb?]]
<p>Both versions tell of the same invented study. Version A has 64 words, version B 42. In A the verb comes after <b>19 words</b> on average, in B after 3. In A no sentence begins with something known, in B every one does.</p>
<p>And then the last line. Version A does not say <b>how large</b> the effect was. Nobody notices this at once, because the text sounds so learned. In B there are 40 minutes. Clear writing is not politeness. It shows what is missing.</p>
<h2>Where does what belong?</h2>
<ul><li><b>Title:</b> the result, not the subject. “A plan known four weeks before lets nurses sleep longer” and not “On sleep in shift work”.</li><li><b>Introduction:</b> what is known, what is not, what we have done. Three paragraphs are often enough.</li><li><b>Methods:</b> so exact that somebody else can repeat it.</li><li><b>Results:</b> first the picture, then the words. Each number with its uncertainty.</li><li><b>Discussion:</b> what follows, what does not, and what else it could have been.</li></ul>
<p>Write the pictures first. Whoever cannot say his result in one picture and one sentence does not know it yet.</p>
<h2>Two committees</h2>
[[code:r12_2||What did they agree on?]]
[[eq:\rho_k=\frac{k\,\rho_1}{1+(k-1)\,\rho_1}||How strongly the mean marks of two groups of k reviewers go together, if two single ones go together with ρ₁. More reviewers, less chance.]]
<p>In 2014 a large conference on learning machines did something brave. It had 166 papers judged <b>twice</b>, by two committees that did not know of each other. Of the 43 papers that the first one accepted, the second one accepted 22. That is <b>51%</b>. With a coin it would have been 27%.</p>
<p>The model in the second part explains this without any ill will. Each reviewer sees the merit, but through his own glasses. With three reviewers, the committees agree on 52%, as in reality. And of the truly best tenth, 19% are rejected. Twelve reviewers would be far better, but who should read all of this?</p>
<h2>What you must believe</h2>
<ul><li><b>There is something like merit</b> that all reviewers try to see. Perhaps they simply value different things, and that would be no mistake.</li><li><b>The two committees judged the same text.</b> They did.</li></ul>
<h2>Exercises</h2>
[[ex:Two single reviewers go together with 0.2. How strongly do two groups of four?||4 · 0.2/(1 + 3 · 0.2) = 0.5.]]
[[ex:20 of 80 papers are accepted by committee 1, and 12 of these also by committee 2. What is the share?||60%.]]
[[ex:Each proposal is accepted in 20% of cases. How likely is nothing after four?||0.8⁴ = 41%.]]''',
discover=r'''
<h2>The question</h2>
<p>Money for research is given out by competition. Everybody writes a proposal, the best ones win. That sounds fair. But what does the competition cost, and what does it bring?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Real numbers</b> from Australia, March 2012: 3,727 proposals, 34 days of work for each one, 731 were funded.</li><li><b>Four ways to choose,</b> with an invented merit and reviewers as in the last program.</li><li><b>The short proposal</b> takes 8 days in place of 34. Because it says less, the reviewers see a little less clearly.</li><li><b>Guess</b> how many days were written for one that was funded.</li></ol>
[[code:r12_3||The price of choosing]]
<h2>Read the result carefully</h2>
<p>For each proposal that got money, <b>173 days</b> were written. Altogether it was about 550 working years, in one year, for one competition. Danielle Herbert and her colleagues have counted this. They also found: whoever worked longer on his proposal did <b>not</b> win more often.</p>
<p>In our model, the long proposal finds the best ones a little better: 72% of the best tenth get money, with the short one 66%. For this, nearly 97,000 days more are written. Whether that is worth it is no longer a question of arithmetic. But one should know the price.</p>
<p>The last line is a suggestion that is really being tried out in some countries: only throw out the weak half, and <b>draw lots</b> among the rest. In our model that is clearly worse for the best ones. Its friends say: it is more honest, because close to the line it is luck in any case. Both are true.</p>
<h2>How to write a proposal</h2>
<ol><li><b>What is the question?</b> In one sentence that your neighbour understands.</li><li><b>Why does nobody know the answer yet?</b></li><li><b>What will you do in the first month?</b></li><li><b>What comes out if you are wrong?</b> A good plan brings something then, too.</li><li><b>What does it cost,</b> and why just that?</li></ol>
<h2>If it is rejected</h2>
<p>Put the letter away for a day. Then make a table with three columns: what the reviewer writes, what he has perhaps not understood, what you change. If two reviewers misunderstand the same place, the place is to blame, and not the reviewers.</p>
<h2>Try to break it</h2>
<ul><li>Write a version C with short sentences in which every sentence begins with something new. What does the first program say, and how does it read?</li><li>In the second program, accept half of all papers. How much more do the committees agree?</li><li>How unclear may the short proposal become before it is worse than the lots?</li></ul>
<h2>Limits</h2>
<ul><li>The program counts words. It cannot see whether a sentence is true or beautiful.</li><li>166 papers from one conference in one year. Other subjects may agree more, or less.</li><li>The merit, the glasses and the 8 days are invented. The 3,727, the 34 and the 731 are not.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a page of your own. Mark the verb in each sentence. Count the words before it.</li><li>Give your summary to somebody from another subject. Let him tell you what you have found.</li><li>Look for a journal that publishes the reviews as well. What did they improve?</li></ol>''',
papers=["cortes2021","herbert2013","plavensigray2017"],film=F("The old oak"),quiz="")

L["c5"]=dict(
lead="Your program is right. Next year somebody wants to change one thing in it. Will he curse you?",
data=[],
understand=r'''
<h2>The tidy workshop</h2>
<p>There are two ways to tidy up a workshop. One can put all <b>hammers</b> together, all saws, all brushes. Or one packs a box for each <b>kind of work</b>: in the box for painting are a brush, a cloth and tape. Both are tidy. If a new kind of brush comes, the first way is good. If a new kind of work comes, the second one is.</p>
<p>Programs are tidied up in the same two ways. A <b>function</b> does one thing: it calculates a price, whoever asks. An <b>object</b> is one thing with everything that belongs to it: a child’s ticket that knows its own price and its own label.</p>
<p>There is no way that is always better. The question is: <b>what will change?</b></p>
<h2>Nobody touches my notes</h2>
<p>You lend somebody your notebook so that he can look something up. He gives it back, and has crossed out two pages, because he did not need them. In programs this happens all the time. A part gets a list, sorts it, throws something away, and says nothing. Whoever comes next calculates with the rest.</p>
<p>Against this there are two old remedies. Give everybody a <b>copy</b>. That is the idea of functional programming. Or lock the notebook away and only answer questions about it. That is the idea of objects.</p>
<h2>Rooms with a counter</h2>
<p>And if the program becomes large? Then what matters is who knows whom.</p>
[[sim:ripple]]
<h2>Three things people get wrong</h2>
[[mis:Good code is code that runs.||It also has to be possible to change it. Most of the work comes after the first day.
Objects are modern, functions are old.||Both ideas are from the time around 1960. Good programs use both.
First quickly, we tidy up later.||Later nobody knows any more who relies on what.]]''',
master=r'''
<h2>Two wishes</h2>
[[code:c5_1||Hammers or boxes?]]
<p>A museum sells tickets for adults and children. The program exists twice, and both versions give the same answers. Now two wishes come.</p>
<ul><li><b>A ticket for a school class.</b> Arranged by functions, one has to open <b>three</b> old pieces. Arranged by objects, none: one writes one new piece.</li><li><b>A new task: how many guides are needed?</b> Now it is the other way round. One new function, or <b>two</b> old objects to open.</li></ul>
<p>Every old piece that is opened can be broken. So one arranges the program so that the likely wish finds a new piece and not an open wound. What is likely, the program does not know. You have to ask the people in the museum.</p>
[[eq:\text{open}_{\text{functions}}=\begin{cases}\#\text{tasks}&\text{new kind}\\0&\text{new task}\end{cases}\qquad\text{open}_{\text{objects}}=\begin{cases}0&\text{new kind}\\\#\text{kinds}&\text{new task}\end{cases}||How many old pieces must be opened. With 3 tasks and 2 kinds it is 3 and 0, or 0 and 2.]]
<h2>Four reports</h2>
[[code:c5_2||In which order?]]
<p>Four small reports work with the same list of prices. Each one is right when it runs alone. If all of them write into the same list, the 24 possible orders give <b>12 different results</b>. And in <b>none</b> of the 24 are all four right. One report turns the prices into euros and leaves them like this. Another one throws the largest and the smallest away.</p>
<p>If each one gets a copy, there is one result, whatever the order. A function that only looks at what it is given, and changes nothing, is called <b>pure</b>. One can test it alone, repeat it, and run it on ten computers at the same time.</p>
<p>The account below shows the other remedy. It may change, but only through its own two doors, and these check. So in ten thousand movements it was never below zero. It has said no 101 times. The open drawer has gone down to −6,346, and nobody was surprised.</p>
<h2>What you must believe</h2>
<ul><li><b>You know roughly what will change.</b> Nobody can prepare for everything. Whoever tries builds a monster.</li><li><b>Everybody keeps to the doors.</b> In Python one can climb through the window. One should not.</li></ul>
<h2>Exercises</h2>
[[ex:Seven kinds of ticket, four tasks. A new kind comes. How many old pieces with functions, how many with objects?||4 and 0.]]
[[ex:Five reports write into the same list. How many orders would one have to test?||5! = 120.]]
[[ex:Each of 30 parts uses each other one. How many arrows are there?||30 · 29 = 870.]]''',
discover=r'''
<h2>The question</h2>
<p>A program has sixty parts, and each one uses two others. That is not many. Now somebody changes one single part. How many others can be affected by it?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Follow the arrows,</b> also around several corners: if A uses B and B uses C, a change in C can reach A.</li><li><b>Three arrangements</b> with about the same number of arrows: everybody uses whom he likes; only downwards; six rooms, each with a counter.</li><li><b>Guess</b> how many of the sixty are reached on average in the first arrangement.</li></ol>
[[code:c5_3||How far does a change travel?]]
<h2>Read the result carefully</h2>
<p>If everybody uses whom he likes, a change reaches <b>44 of 60</b> parts on average. With nearly the same number of arrows and six rooms it is <b>4.5</b>. The number of connections has hardly changed. Only the question of who may knock at whose door has been settled.</p>
<p>In the second column from the right, one part reaches nearly all in every arrangement. That is the one at the very bottom, on which everything stands. It should change as rarely as possible. And in the first arrangement, 44 parts hang together in circles: none of them can be understood without the others.</p>
<p>Below one sees how suddenly this happens. With one arrow for each part, a change reaches 14%. With two it is <b>81%</b>. In between lies a threshold, as with an epidemic. That is why programs become unmanageable not slowly but one day.</p>
<p>David Parnas described the remedy in 1972: do not cut a program into the steps in which it runs. Cut it so that each part <b>hides one decision</b> that could change. Alan MacCormack and his colleagues have measured such arrows in real programs. Mozilla was rebuilt on purpose in 1998, and afterwards a change travelled much less far in it than before.</p>
<h2>Try to break it</h2>
<ul><li>Give the museum a fourth kind and a fourth task at the same time. Which arrangement is better now?</li><li>Let one room in the third arrangement ignore the counter. How far does a change travel then?</li><li>Make the list in the second program a tuple, which cannot be changed. What happens?</li></ul>
<h2>Limits</h2>
<ul><li>An arrow says that a change <b>can</b> travel, not that it does.</li><li>Our sixty parts are drawn by lot. Real programs have a history.</li><li>Copies cost memory. With large tables one does not make them, but agrees that nobody writes.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a program of yours that is older than half a year. Change one small thing. Write down how many places you had to look at.</li><li>Draw its parts as dots and the uses as arrows. Is there a circle?</li><li>Find one decision that could change, a file format for example. In how many places does your program know about it?</li></ol>''',
papers=["parnas1972","hughes1989","maccormack2006"],film=F("Rooms with a counter"),quiz="")

L["e4"]=dict(
lead="Every night, nine steps run one after the other. Tonight the fourth one breaks, at three o’clock. What is there at breakfast?",
data=[],
understand=r'''
<h2>The bakery at night</h2>
<p>Bread for the morning is made at night, in steps. First the dough, then it rests, then it is baked, then it is packed. Nobody can bake before there is dough. But while one dough rests, the other one can be kneaded.</p>
<p>With data it is the same. At night the sales are <b>fetched</b>, <b>cleaned</b>, joined with others, and in the morning a report lies on the table. Such a chain is called a <b>pipeline</b>. The steps are the harmless part. The interesting question is: what happens if one of them breaks, and all people are asleep?</p>
[[sim:night]]
<h2>Clean first, or store first?</h2>
<p>There are two schools. The older one cleans the vegetables at the market and only carries home what it needs: fetch, <b>change, store</b> (ETL). The newer one carries everything home and cleans it there: fetch, <b>store, change</b> (ELT). The second one needs more space. But if you notice in March that you have thrown away the wrong leaves since January, the first one can only say sorry.</p>
<h2>Three things people get wrong</h2>
[[mis:If it breaks, simply start it again.||Only if that does no harm. Otherwise half of the day is counted twice.
The lamp is green, so the numbers are right.||Green means: no step has complained. An empty file does not complain either.
A pipeline that never breaks is a good one.||One that never says anything is perhaps only deaf.]]''',
master=r'''
<h2>One night</h2>
[[code:e4_1||Who waits for whom?]]
<p>Whoever writes down for each step <b>what it needs</b>, and not at what time it should begin, gets a lot for nothing. A program can find out the order. It sees what can run side by side. And after a failure it knows what is still missing. Such a drawing with arrows and without a circle is called a directed graph without cycles, in short DAG.</p>
[[eq:T\;\ge\;\max_{\text{path}}\sum_{k\in\text{path}}t_k||No number of helpers is quicker than the longest chain of steps that wait for each other.]]
<p>With one hand the report is ready at 5:05, with two at <b>3:45</b>. A third one would not help any more, because 3:45 is the longest chain.</p>
<p>Now step 4 breaks at 3:00. If one begins again from the start, it is ready at 6:55, and that is too late. If one only makes up for <b>what is missing</b>, it is ready at 5:35. The difference is a small book in which every finished step makes a tick.</p>
<h2>Twice must be the same as once</h2>
[[code:e4_2||Four thousand rows too many?]]
<p>In thirty nights the loading broke off on three days, once even twice. Each time it was started again. If the program simply writes behind what is already there, the table holds 32,400 sales in the end in place of 30,000. That is <b>8% too much</b>, and nobody has done anything wrong. If somebody then loads two days once more “to be safe”, it becomes even more.</p>
<p>The second version first clears the day and then writes it, and both together count only <b>completely or not at all</b>. One can run it ten times. This property has a long name, <b>idempotent</b>, and it is the most important word of this lesson.</p>
<p>At the bottom is the argument for keeping the raw rows. The prices were already in euros since day 12. With raw rows one changes one line and calculates everything again. Without them, 19,000 rows are wrong for ever, or at least can no longer be checked.</p>
<h2>What you must believe</h2>
<ul><li><b>The source still has yesterday tomorrow.</b> If not, store it first, before you do anything else.</li><li><b>A step only uses what is written down as its need.</b> A secret look at another table destroys the drawing.</li></ul>
<h2>Exercises</h2>
[[ex:Steps: A 20 min, B 30 min, C 10 min. C needs A and B. How long with one hand, how long with two?||60 and 40 minutes.]]
[[ex:Each of nine steps goes well in 99% of the nights. How often does all go well?||0.99⁹ = 91%. So something breaks about every eleventh night.]]
[[ex:1,000 rows are loaded, it breaks after 700 and is started again. How many rows are there if it simply writes on?||1,700.]]''',
discover=r'''
<h2>The question</h2>
<p>Two hundred nights, and the lamp was green in every one. We have hidden four faults, all of a kind that really happens. Which test finds which one?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Four faults:</b> an empty file; the file from yesterday once more; prices in cents in place of euros; 40% of the prices missing.</li><li><b>Five tests,</b> each one a single line.</li><li><b>Guess</b> how wrong the yearly sum becomes if nobody looks.</li></ol>
[[code:e4_3||The green lamp]]
<h2>Read the result carefully</h2>
<p>With a green lamp the sum is 12.29 million. The truth is 8.50. That is <b>45% too much</b>, and nearly all of it comes from one single night in which the prices were in cents. No step has reported an error, because for a computer 4,000 is a number like 40.</p>
<p>Each fault is found by at least one test, but no test finds all. The test for the number of rows raises <b>two false alarms</b>, on nights 47 and 84. Do you see why? They lie exactly one week after the two bad nights. The test compares with last week, and last week was wrong. So one should compare with days that have passed the test themselves.</p>
<p>Sebastian Schelter and his colleagues described in 2018 how a large company does this: one writes down what one <b>expects</b> of the data, like tests for a program, and bad data are held back before anybody calculates with them.</p>
<h2>Try to break it</h2>
<ul><li>Think of a fault that passes all five tests. (It is not hard.) What would a sixth test look like?</li><li>Correct the test for the number of rows so that the false alarms disappear.</li><li>In the first program let step 6 break in place of step 4. Is it still ready in time?</li></ul>
<h2>Limits</h2>
<ul><li>The shop, the times and the faults are invented.</li><li>We have built the order and the plan ourselves. Tools such as Airflow or Snakemake do the same and much more, and also start by the clock.</li><li>With real data the borders of the tests are a question of taste: narrow borders cry often, wide ones sleep.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down the steps of your morning. What needs what? Where is the longest chain?</li><li>Take a program that writes a file. Run it twice. Is the result the same as once?</li><li>Write three sentences about a table of yours that begin with “It would be strange if…”. These are your tests.</li></ol>''',
papers=["koster2012","schelter2018","vassiliadis2009"],film=F("Three in the morning"),quiz="")

L["e9"]=dict(
lead="Every disk breaks, every line fails, everybody makes mistakes. And still the telephone rings. How is that done?",
data=[],
understand=r'''
<h2>Two ropes</h2>
<p>A climber does not hang on the best rope in the world. He hangs on <b>two</b> good ones. Each one can tear. That both tear in the same moment is very rare. Unless he has laid both over the same sharp edge.</p>
<p>That is nearly the whole art. One does not build things that never break, because there are none. One builds so that it <b>does not matter much</b> if one breaks. And then one looks for the sharp edge.</p>
<h2>Please hold the line</h2>
<p>The power fails for ten seconds in a shop on the internet. That is not bad. But in these ten seconds everybody presses the button again. And again. When the power comes back, six times as many people stand in front of the door as before. The shop cannot serve them, so they press again. The power has been back for a long time, and the shop is still <b>dead</b>.</p>
[[sim:storm]]
<h2>Three things people get wrong</h2>
[[mis:If something fails, ask again at once.||Everybody does that. Then the help is the harm.
Two are twice as safe.||Far safer than that, if they fail independently. Hardly safer, if they hang on the same socket.
The mean is good, so all are well.||The mean hides those who are angry.]]''',
master=r'''
<h2>Chains and twins</h2>
[[code:e9_1||How long is it out of order?]]
[[eq:A_{\text{chain}}=\prod_i A_i\qquad A_{\text{twins}}=1-(1-A)^2||In a chain, all have to work. With twins, one is enough. A is the share of time in which a part works.]]
<p>One part that works 99.9% of the time is out of order for 8.8 hours a year. A shop that needs <b>six</b> such parts is out of order for 52 hours. Each one is good, and together they are not. If each one is there twice, 0.05 hours are left, three minutes. That looks like magic.</p>
<p>But if only <b>5%</b> of the failures hit both twins at once, because they stand in the same room or run the same faulty program, it is 2.7 hours, about fifty times as much. The independence was worth more than the second machine.</p>
<p>The last table is about money. Whoever has two large machines pays for 100% that stand idle. With five small ones it is 25%, with eleven only 10%. That is why large systems are made of many small parts.</p>
<h2>The storm</h2>
[[code:e9_2||Ten seconds]]
<p>The server can do 120 requests a second, and 90 come. There is plenty of room. After ten seconds of standstill 900 are waiting. If nobody asks again, all is well after 24 seconds.</p>
<p>If everybody asks again after two seconds, it <b>never</b> becomes well again. The server works all the time, at full strength, and answers nobody in time. Every answer goes to somebody who has given up long ago. Nathan Bronson and his colleagues call this a metastable failure: the cause has long gone, and the failure keeps itself alive.</p>
<p>Waiting longer and longer is good manners, but alone it does not save the shop here. What helps is a server that <b>says no in time</b>. If 200 are waiting, it takes nobody else. Then those inside get their answer, and the queue melts. Together with patient customers, the rush is also hardly more than half as large: 364 in place of 630 in the worst second.</p>
<p>The last lines show the threshold. After a standstill of one second everything is fine. After two seconds, nothing is. The same system, the same load. Such a thing sleeps for months and then wakes up.</p>
<h2>What you must believe</h2>
<ul><li><b>Failures are independent.</b> Look for what all have in common: power, version, password, person.</li><li><b>The replacement works.</b> Whoever has never tried it does not know. At Netflix a program therefore switches off machines at random, during working hours.</li></ul>
<h2>Exercises</h2>
[[ex:A chain of three parts, each 99%. How large is the share of time in which it works?||0.99³ = 97.0%.]]
[[ex:Two independent parts, each works 90% of the time. One is enough. What is the share?||1 − 0.1² = 99%.]]
[[ex:Promised: 99.9% in a month of 30 days. How many minutes may it be out of order?||0.001 · 43,200 = 43 minutes.]]''',
discover=r'''
<h2>The question</h2>
<p>Forty thousand requests. The mean is 165 milliseconds, that is quick. But angry letters keep coming. What is wrong, and where?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>For each request</b> we have noted: place, device, version of the program, server, and how long each of four stations took.</li><li><b>We have hidden one fault.</b> It only shows if two things come together.</li><li><b>Guess</b> how many people meet it on a day if they send 20 requests each.</li></ol>
[[code:e9_3||One in a hundred]]
<h2>Read the result carefully</h2>
<p>The mean says nothing. Half of the requests are done after 115 milliseconds. But one in a hundred waits longer than <b>1.6 seconds</b>. Only 3% are slow. Whoever sends 20 requests a day, however, meets one with a chance of <b>46%</b>. A rare fault is not rare for those who come often.</p>
<p>Now the search. Place: nothing. Device: nothing. Version v9: 12%. Server s6: 24%. Both together: <b>100%</b>. So it is neither the new version alone nor the server alone. Whoever only looks at one column finds two half culprits. And the trace of a single request shows the station: the prices, 1,516 milliseconds.</p>
<p>To be able to ask such questions afterwards, one has to write down enough <b>beforehand</b>. This is called observability: numbers over time, notes about single events, and traces that follow one request through all stations.</p>
<h2>How good is good enough?</h2>
<p>The last lines are an agreement. 99.9% means: <b>43 minutes</b> a month may be out of order. This is no shame, it is a budget. As long as something is left of it, one may try new things. If it is used up, one repairs first. Each further nine costs far more effort than the last one, and a shop does not need what a pacemaker needs.</p>
<h2>Try to break it</h2>
<ul><li>In the second program, let only 60 requests a second come in place of 90. How long may the standstill be now?</li><li>Hide a fault that only shows with three things together. Does the search still find it?</li><li>Let half of all failures hit both twins. Is the second machine still worth it?</li></ul>
<h2>Limits</h2>
<ul><li>Our parts fail by chance and at any time in the same way. Bianca Schroeder and Garth Gibson have looked at nine years of real failures in large computers, and there they come in clusters.</li><li>The shop, the server and the fault are invented.</li><li>Most large failures are not caused by broken machines but by changes that somebody has made. Our program knows nothing of this.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Which single thing in your house, if it breaks, stops the most others?</li><li>Where are your photos? Are the two copies really independent?</li><li>Look for the report on a large failure of an internet service. Many companies publish them. What was the first cause, and what kept it alive?</li></ol>''',
papers=["basiri2016","bronson2021","schroeder2010"],film=F("Two ropes"),quiz="")

L["p3"]=dict(
lead="A child is ill, and four diseases look alike. In each of its cells, thousands of genes are at work. Can one ask them?",
data=["genes.csv"],
understand=r'''
<h2>A library in each cell</h2>
<p>In nearly every cell of your body lies the same library, with about twenty thousand recipes. A liver cell and a nerve cell have the same books. They only <b>read different ones</b>. If one could look into a cell and count which recipes are being copied at the moment, one would know what kind of cell it is, and perhaps what is wrong with it.</p>
<p>One can. Machines read the copies in tiny scraps and count them. For each gene there is a number: read a lot, or hardly at all. This is called <b>gene expression</b>.</p>
<h2>A torn letter</h2>
<p>The scraps are short, and they come without an address. So one takes the whole book and looks for the place where each scrap fits. And now and then a letter in it is wrong: perhaps the machine has misread, perhaps the patient really has another letter there. How does one tell the two apart?</p>
[[sim:pileup]]
<h2>Four tumours</h2>
<p>There are four kinds of cancer in children that look alike under the microscope, as small round blue cells. They need different treatment. In 2001 Javed Khan and his colleagues measured the genes in samples of such tumours, and asked whether a computer can tell them apart. We have their numbers here.</p>
<h2>Three things people get wrong</h2>
[[mis:Found the gene for it!||Mostly there are hundreds that differ a little, and in the next study partly others.
More genes, a better answer.||Most of them say nothing about this question, and together they drown those that do.
The computer makes the diagnosis.||It sorts numbers from one laboratory. A diagnosis needs people, further tests, and somebody who answers for it.]]''',
master=r'''
<h2>From scraps to numbers</h2>
[[code:p3_1||Six thousand scraps]]
<p>The book has 3,000 letters here, in reality it is three billion. For twelve letters in a row there are 4¹² = 16.8 million possibilities, so in our small book they hardly ever occur twice. One looks them up in an <b>index</b>, as in a dictionary, and compares the rest.</p>
<p>Then one counts. Gene B has 3,679 scraps, gene C only 1,513. But C is much shorter. For each 1,000 letters, <b>C is read more often</b>: 7,565 against 6,132. Whoever forgets the length finds long genes everywhere.</p>
<p>Now the letters. The machine misreads one in a hundred. So at <b>1,034</b> places at least one scrap says something else than the book. If one asks for a fifth of the scraps, <b>one single place</b> is left, and it is the right one: 162 of 322. Half, because everybody has two copies of each book, one from the mother and one from the father.</p>
[[eq:P(X\ge k)=\sum_{i\ge k}\binom{n}{i}e^{i}(1-e)^{n-i}||How likely it is that at least k of n scraps show another letter only because the machine misreads with probability e.]]
<h2>Which tumour?</h2>
[[code:p3_2||Eighty-three samples]]
<p>We learn from 63 samples. For each kind of tumour we calculate a <b>typical</b> one, and a new sample belongs to the nearest type. With the best single gene, 8 of 20 new samples are placed rightly. With ten it is <b>19</b>, with a hundred all <b>20</b>. And with all 2,308 only 15.</p>
<p>So more is not better. Most genes have nothing to do with the question. Each one adds a little noise, and two thousand times a little is a lot. Robert Tibshirani and his colleagues showed with just these samples in 2002 that a few dozen genes are enough.</p>
<h2>What you must believe</h2>
<ul><li><b>The new samples come from the same laboratory.</b> With another machine all numbers can be shifted.</li><li><b>It is one of the four.</b> Our program has no fifth answer. It would call a healthy cell a tumour as well.</li></ul>
<h2>Exercises</h2>
[[ex:Gene A has 600 scraps and 3,000 letters, gene B 300 scraps and 1,000 letters. Which one is read more often?||B: 300 against 200 for each 1,000 letters.]]
[[ex:20,000 genes, none of them differs. How many have a p value below 0.01?||About 200.]]
[[ex:4 scraps cover a place, and the patient has two different letters there. How likely is it that all 4 show the same one of the two copies?||2 · 0.5⁴ = 12.5%.]]''',
discover=r'''
<h2>The question</h2>
<p>Twenty genes, 19 of 20 samples right. One could write: “We have found the twenty genes for it.” Three tests, before we do.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Genes by lot.</b> How good are any twenty?</li><li><b>Two halves.</b> If one learns from other samples, does one find the same genes?</li><li><b>Names by lot.</b> We deal out the tumours like cards. Now there is nothing to find. What does the calculation find?</li></ol>
[[code:p3_3||The twenty genes?]]
<h2>Read the result carefully</h2>
<p><b>By lot:</b> twenty genes that nobody has chosen get 11.7 of 20 right on average, and a hundred get 13.6. That is far more than guessing. The tumours differ in so many genes that one stumbles over them. So “these genes can tell them apart” is no proof that they have something to do with the cause. In 2011 David Venet and his colleagues tested this for breast cancer: signatures that had nothing to do with cancer, one of them about laughter after a meal, also went together with survival. Of 47 published ones, 28 were not better than genes drawn by lot.</p>
<p><b>Two halves:</b> of the best twenty genes, only <b>7</b> are the same. Both lists are good. Neither is “the” list.</p>
<p><b>Names by lot:</b> if one chooses the genes with all samples first and tests afterwards, <b>56%</b> are right, although there is nothing to find. If one chooses anew each time without the tested samples, it is 29%, and that is nothing. The first number has been wrongly printed in many papers. The samples that were to test had already helped to choose.</p>
<h2>One patient</h2>
<p>So what can twenty thousand genes tell about <b>one</b> person? With tumours a good deal, if it is about <b>which kind</b>. With the question of how it will go on, much less: there, age, treatment and chance have their say as well. And always: a result for a person needs a check with a second method. A laboratory result is the beginning of a conversation, and not its end.</p>
<p>And one more thing. Behind many of these rows stands a child. Whoever works with such numbers should think of this now and then.</p>
<h2>Try to break it</h2>
<ul><li>In the first program, let the machine misread five in a hundred. Does the border of a fifth still hold?</li><li>Leave out one kind of tumour when learning. What does the program say about these samples?</li><li>Give the program a fifth answer: “I do not know”, if the two nearest types are nearly equally far away.</li></ul>
<h2>Limits</h2>
<ul><li>20 samples in the test. 19 or 20 right is no difference.</li><li>Many samples do not come directly from a child but from cells that are grown in the laboratory. Among those to learn from, all of two kinds (NB and BL) do. So the program may partly have learned “grown in a dish”.</li><li>The numbers were measured in 2001 with an older method, and the authors had already left out genes that were hardly read.</li><li>The scraps in the first program are invented, and our book has no repeated passages. In the real one, half consists of repetitions.</li><li>This is a lesson about data. It is no medical advice.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Look for a news item “gene for … discovered”. How many people were examined? Has it been repeated?</li><li>Whom would you ask before your own genes are read? They tell something about your brothers and sisters, too.</li><li>Take a data set with many columns. Shuffle the answer and run your whole analysis once more. What comes out?</li></ol>''',
papers=["khan2001","tibshirani2002","venet2011"],film=F("A library in each cell"),quiz="")

L["e10"]=dict(
lead="The model is finished, there was cake, everybody has gone home. In a year it will be wrong. How does one notice?",
data=[],
understand=r'''
<h2>A garden, not a statue</h2>
<p>A statue is finished when it is finished. A garden is never finished. If you leave it alone for one summer, you do not find it as you left it. Nobody has done anything to it. That is just why.</p>
<p>A model is a garden. It has learned from yesterday, and it is asked about tomorrow. Between the two the world goes on: roads are built, prices rise, people change their habits. The model does not notice any of this. It gives the <b>same answers with the same confidence</b>.</p>
[[sim:launch]]
<h2>Two kitchens</h2>
<p>There is a second way to become wrong, and it happens on the first day. In the laboratory a researcher cooks with the good scales. In the restaurant somebody else cooks from the same recipe, with a cup in place of the scales. The program that <b>learns</b> and the program that <b>answers</b> are often two programs, written by two teams. If they calculate the same thing in different ways, the best model is worth nothing.</p>
<h2>One in twenty first</h2>
<p>Miners used to take a small bird with them, a canary. It noticed bad air before the people did. When a new model comes, one does not give it to everybody. One gives it to <b>one in twenty</b> and looks. If something goes wrong, it goes wrong for few, and one can go back.</p>
<h2>Three things people get wrong</h2>
[[mis:The model is good, we have tested it.||On the day of the test. What is the date today?
A new model every week, by itself, then nothing can happen.||Then it also learns by itself from a week with wrong numbers.
It is better on average, so out with it.||Look at whom it has become worse for.]]''',
master=r'''
<h2>In the laboratory and at the counter</h2>
[[code:e10_1||The same recipe, two kitchens]]
<p>An app says how many minutes the food will take. In the laboratory it is 2.0 minutes off on average. At the counter it is <b>9.7</b>. The model is the same, to the last digit.</p>
<p>Three small things are to blame. The distance comes in <b>miles</b>, but the model has learned with kilometres. The clock is one hour behind. And the third one is the meanest: in the laboratory one counted <b>all orders of the hour</b>. At the counter one only knows those up to now. The model had learned with a number from the future.</p>
<p>If the miles are put right, 4.9 minutes are left. Putting the clock right changes nothing, because the number of orders says nearly the same. The rest only goes away if one learns anew, with what one <b>really knows at that moment</b>: 2.3.</p>
<p>The last line is the remedy, and it takes ten minutes. Send the same 200 orders through both kitchens and compare the numbers. The distance agrees in 0%, the orders in 6%. No statistics are needed to see this.</p>
<h2>A year</h2>
[[code:e10_2||Who looks after it?]]
[[eq:\text{train anew, if}\quad\bar e_{\text{this week}}>1.25\cdot\bar e_{\text{launch}}||Compare the mistake of this week with that of the first day. If it is more than a quarter larger, a new model is made.]]
<p>If nobody looks, the mistake grows from 1.9 to <b>13.2</b> minutes in a year. That was to be expected. The next lines are more interesting. A new model <b>every week</b> is off by 3.3 minutes on average. That is no better than one every thirteen weeks! How can that be?</p>
<p>In week 41 a clock ran wrong, and all times in the table were three times too long. The weekly model learned this obediently. Its worst week, 11.3, comes from there, and not from the closed bridge. The last line has <b>two gates</b>: data that look strange do not get in, and a new model does not get out if it is not better than the old one. It trains 10 times in place of 52, and with 2.5 minutes it is the best.</p>
<h2>How does it answer?</h2>
<ul><li><b>In advance, at night,</b> for everybody. Cheap and quick to look up, but from yesterday.</li><li><b>When asked.</b> Fresh, but somebody is waiting.</li><li><b>In small groups.</b> A graphics card calculates eight questions nearly as quickly as one. So one collects for a few thousandths of a second and then sends them off together.</li></ul>
<h2>What you must believe</h2>
<ul><li><b>The truth arrives some day.</b> Whether the food was late, one knows after an hour. Whether a loan is paid back, after years. Until then one can only watch what goes in.</li><li><b>Somebody is responsible.</b> An alarm that nobody reads is decoration.</li></ul>
<h2>Exercises</h2>
[[ex:One answer takes 50 ms, eight together take 120 ms. How many answers a second, one by one and in groups?||20 one by one. 8/0.12 = 67 in groups.]]
[[ex:On the first day 2.0 minutes, this week 2.4. Is the alarm raised at 25%?||No. The limit is 2.5.]]
[[ex:1,000 people use it in an hour. The new version harms 4%. How many are harmed in an hour if one in twenty gets it, and how many if all do?||2 and 40.]]''',
discover=r'''
<h2>The question</h2>
<p>A new model makes smaller mistakes. For 4% of the orders, those to the island, it is far off, and nobody knows it. How many people get angry before somebody notices?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Three ways:</b> all at once; one in twenty first, and stop if it cannot be luck; or in the <b>shadow</b>, where the new one calculates along and nobody sees its answers.</li><li><b>Angry</b> is whoever has to wait more than twelve minutes longer than promised.</li><li><b>And a second case:</b> a program that chats with customers. Somebody has improved its instructions. Two hundred questions with known answers are asked before and after.</li></ol>
[[code:e10_3||The island]]
<h2>Read the result carefully</h2>
<p>If all get the new model at once, <b>967</b> people are angry in one day. With one in twenty it is <b>2</b> on average, because after an hour or so it is stopped. In the shadow it is nobody.</p>
<p>In the first case nobody notices anything, and that is no exaggeration. If all have the new one, <b>there is nobody left to compare with</b>. One only sees many complaints and does not know whether it was the rain.</p>
<p>Without the island, the new model is better by a quarter: 1.76 minutes in place of 2.39. So the laboratory was not wrong. It had only forgotten to ask about the island.</p>
<h2>The same questions, every time</h2>
<p>Now the chat program. Before, it answered 166 of 200 questions rightly, afterwards 171. Better, then? By chance alone such a difference comes about in <b>33%</b> of cases. And below stands what really happened: questions about refunds have fallen from 40 to <b>34</b> of 50. Whoever only reads the sum brings trouble to those who want their money back.</p>
<p>With large language models one more thing comes in: they often belong to somebody else, and he changes them. Lingjiao Chen, Matei Zaharia and James Zou asked the same service the same questions in March and in June 2023. On one task the share of right answers fell from 84% to 51%. The name on the door was the same. So keep a <b>fixed list of questions</b>, and ask it after every change, also after those that you have not made yourself.</p>
<h2>A page for the drawer</h2>
<p>Eric Breck and his colleagues have written down 28 tests for this in 2017. If you only do five things, do these:</p>
<ol><li>The same rows through both kitchens.</li><li>A border for each number that comes in.</li><li>The mistake over time, for each group, and not only for all.</li><li>One in twenty first.</li><li>The old model in the drawer, and a tried way to go back to it within a minute.</li></ol>
<h2>Try to break it</h2>
<ul><li>In the second program, let the truth arrive three weeks late. Which way suffers most?</li><li>Make the island smaller: 0.4% of the orders. How long does it take now until somebody notices?</li><li>The gate only lets in data that look usual. What if the world really changes overnight?</li></ul>
<h2>Limits</h2>
<ul><li>The app, the bridge, the clock and the island are invented. We have built the traps ourselves, so we knew where to look.</li><li>Our model is a straight line with two numbers. Large ones break in ways that are harder to see.</li><li>One hour is enough here because a thousand orders come. A small shop has to wait for weeks.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a forecast that you use every day, weather or travel time. Write down for two weeks what it says and what happens. Does it become worse?</li><li>Write down ten questions for a chat program and the answers that you expect. Ask them again in three months.</li><li>You have now gone through ninety lessons. Take the first one again. What do you read differently?</li></ol>''',
papers=["breck2017","gama2014","chen2024"],film=F("The morning after"),quiz="")
