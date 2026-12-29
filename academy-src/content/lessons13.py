"""The remaining lessons, tenth part: reviewing studies, how machines see, forecasts and recommendations, models in the world, a language model. Same form as lessons12.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts12.py
L["r3"]=dict(
lead="Thirteen studies ask the same question and give thirteen answers. Before one counts them, one should ask which ones are missing.",
data=["bcg.csv"],
understand=r'''
<h2>Thirteen answers</h2>
<p>Does the BCG vaccine protect against tuberculosis? Between the 1930s and the 1960s, doctors in many countries began large trials. One of them found that the vaccine prevents <b>four of five</b> cases. Another one, the largest of all, in the south of India, found <b>nothing</b>.</p>
<p>What does one do? One can look for the study one likes best. One can count: so many for, so many against. Both are bad ideas. A study with 80 people would then count as much as one with 80,000.</p>
<h2>Put them on the scales</h2>
<p>A <b>meta-analysis</b> gives each study a weight. The more exactly it has measured, the more it counts. Then it takes the mean. But first of all comes the work that nobody sees, the <b>systematic review</b>:</p>
<ul><li>Write down the question, before you search.</li><li>Search everywhere, also for what was never printed.</li><li>Decide by fixed rules which studies count. Two people do it, independently.</li><li>Say for each study how far one can trust it.</li></ul>
<h2>The drawer</h2>
<p>Imagine a remedy that does nothing. Many teams test it. Most of them find nothing, and put their work <b>into a drawer</b>. One or two find something by luck, and it is printed. Whoever reads only what was printed sees nothing but successes.</p>
<p>The drawer leaves a trace. Draw a dot for each study, large ones on top, small ones below. If everything was printed, the dots form a funnel standing upside down, even on both sides. If one corner is empty, somebody has been silent.</p>
[[sim:pool]]
<h2>Three things people get wrong</h2>
[[mis:Many studies together are always right.||If all of them have the same fault, the mean has it, too. It is only more certain of it.
One takes the mean, and that is the result.||If the studies differ by more than luck, the interesting question is why.
A study that finds nothing is worthless.||Without it, the mean is wrong.]]''',
master=r'''
<h2>Weights</h2>
[[eq:\hat\theta=\frac{\sum_i w_i\,y_i}{\sum_i w_i},\qquad w_i=\frac{1}{v_i+\tau^2}||y: what the study found, here the logarithm of the risk ratio. v: its uncertainty, squared. Tau squared: how much the truths themselves differ. If it is zero, one believes that all measure the same thing.]]
[[code:r3_1||Thirteen trials]]
<p>Luck alone would explain a spread of about 12. One sees 152. So <b>92%</b> of the differences are not luck. This share is called I². If one pretends that all have measured the same thing, the result is 0.65, with a very narrow interval. If each trial may have its own truth, it is <b>0.49</b>: half of the cases are prevented, on average.</p>
<p>But read the last line as well. A new trial, in a new place, could find anything between 0.14 and 1.77. The mean is well known. What will happen in <b>your</b> town is not.</p>
<h2>Why do they differ?</h2>
[[code:r3_2||Far from the equator]]
<p>Near the equator the vaccine prevented 30% of the cases, far from it 61%. Once the latitude is known, the unexplained spread falls from 0.31 to 0.14. Why this is so is still discussed. Many researchers think that near the equator people often meet harmless relatives of the bacterium, which already protect a little, or get in the way of the vaccine.</p>
<p>Be careful here. Nobody has drawn the latitude by lot. The trials far from the equator also differ in other things.</p>
<h2>What you must believe</h2>
<ul><li><b>The studies ask the same question.</b> Apples and pears may be put together only if the question is about fruit.</li><li><b>Each study is sound in itself.</b> No weight can heal a bad trial.</li><li><b>None is missing</b> because of what it found.</li></ul>
<h2>Exercises</h2>
[[ex:Two studies find 2 and 6. The variances are 1 and 3. What is the mean if both measure the same thing?||The weights are 1 and 1/3. (2 + 2) / (4/3) = 3.]]
[[ex:Now the truths differ, too, with tau² = 1. What is the mean?||The weights are 1/2 and 1/4. (1 + 1.5) / 0.75 = 3.33. The smaller study counts for more now.]]
[[ex:With 11 studies one would expect a spread of 10 by luck. One sees 40. How large is I²?||(40 − 10) / 40 = 75%.]]''',
discover=r'''
<h2>The question</h2>
<p>A remedy does nothing at all. Forty studies have been printed. How likely is it that all of them together look like a clear success, if failures often stay in the drawer?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The drawer:</b> a study without a clear success is never printed in 0, 50 or 90% of the cases.</li><li><b>Two worlds:</b> in one the remedy does nothing, in the other one it helps a little, by 0.3.</li><li><b>A detector:</b> does the funnel look lopsided? Egger’s test asks whether small studies find more than large ones.</li><li><b>Guess:</b> at which size of the drawer does it become dangerous?</li></ol>
[[code:r3_3||The drawer]]
<h2>Read the result carefully</h2>
<p>If everything is printed, 2% look like a clear success, just as promised. If half of the failures vanish, it is still only 9%. But if nine of ten vanish, <b>86%</b> of these reviews find a clear effect of something that does nothing.</p>
<p>And the detector? In this worst case it gives the alarm in 40%. So in more than half of the cases <b>nobody notices anything</b>. If the remedy does help a little, the same drawer is noticed in 90% of the cases, because then more is missing at the lower edge.</p>
<p>This is why it is better to know about the studies <b>before</b> they are finished. Since 2005 many medical journals print a trial only if it was announced in a public register before it began.</p>
<h2>Try to break it</h2>
<ul><li>Make all studies equally large. What can the detector still see?</li><li>Let small studies really have a larger effect, without any drawer. Does the alarm go off?</li></ul>
<h2>Limits</h2>
<ul><li>In our world a study is either printed or not. In truth, people also print the one good number out of ten.</li><li>A lopsided funnel can have other causes: small trials often treat sicker people.</li><li>The table contains 13 trials from 1948 to 1980. What the vaccine does today, for whom, is a question for current reviews.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a question from your life: does homework help? Write down, before you search, which studies would count.</li><li>Look in the register ClinicalTrials.gov for a remedy that you know. How many trials are finished without results?</li><li>Read the abstract of a review. Does it say how much the studies differed?</li></ol>''',
papers=["dersimonian1986","colditz1994","egger1997"],film=F("The drawer"),quiz="")

L["a3"]=dict(
lead="A picture is a table of numbers. How does one find a face in a table? By looking through a very small window, everywhere.",
data=["digits.csv"],
understand=r'''
<h2>A line that made a cell crackle</h2>
<p>At the end of the 1950s, David Hubel and Torsten Wiesel listened to single nerve cells in the brain of a cat. They showed the animal dots, bright ones and dark ones, for hours. The cell remained nearly silent. Then they pushed a glass slide into the projector, and the cell went off like a machine gun. It was not the dot on the slide that had excited it. It was the <b>edge of the glass</b>, a faint line moving across the screen, in just one direction.</p>
<p>So the first cells in the visual brain do not see cats. They see <b>edges</b>. Other cells put edges together to make corners, corners to make shapes.</p>
<h2>A window that wanders</h2>
<p>A machine can do it in the same way. Take a tiny window, three by three pixels. Write a number at each place: minus on the left, plus on the right. Lay it on the picture, multiply, add up. If it is dark on the right and light on the left, the sum is large. On a plain surface it is zero. Then push the window on by one step.</p>
<p>This wandering window is called a <b>convolution</b>. The trick: it is <b>the same window everywhere</b>. Whoever has learned what an edge is on the left does not have to learn it again on the right. A network built from such windows is a <b>convolutional network</b>. And nobody writes the numbers into the window. It learns them from examples.</p>
[[sim:window]]
<h2>Three things people get wrong</h2>
[[mis:The machine sees what we see.||It gives the right name. What it looked at in order to find it is another question, and sometimes the answer is embarrassing.
Somebody has told it what an ear looks like.||Only the right answers were given. The windows have formed by themselves.
If it is 99% certain, it is certain.||It has never learned to say “I do not know this at all”. Show it noise, and it will still name a digit.]]''',
master=r'''
<h2>The window</h2>
[[eq:h_{ij}=\max\Big(0,\ \sum_{a=0}^{2}\sum_{b=0}^{2}w_{ab}\,x_{i+a,\,j+b}+w_0\Big)||At the place i, j: lay the window on the picture, multiply, add up. What is below zero counts as nothing.]]
[[code:a3_1||A window on a zero]]
<p>In the middle you see where the zero becomes dark towards the right, and on the right where it becomes dark downwards. Eight windows have only <b>80 numbers</b> to learn. If each pixel were joined with each answer, it would be 18,720. And if the picture moves by one step, the answer moves by one step, too.</p>
<h2>A small network that learns</h2>
<p>Twelve windows, then for each small field only the strongest answer, then a vote on ten digits. For comparison: a vote that knows each pixel only on its own.</p>
[[code:a3_2||Learning the windows]]
<p>With new digits, both are right in 92% of the cases. So was all the trouble for nothing? Move the pictures by a <b>single pixel</b>. A person would hardly notice. The vote on single pixels falls to 43%, the network with windows to 55%. It holds out better, but it, too, suffers badly, because at the end it does count in which field something was found. Large networks help themselves with many layers, and by moving the pictures about while they learn.</p>
<h2>What you must believe</h2>
<ul><li><b>Neighbours belong together.</b> For pictures and sounds this is true. For a table with age, income and postcode it is nonsense.</li><li><b>The same thing means the same everywhere.</b> In a passport photo the eyes are always at the top.</li><li><b>The new pictures come from the same world</b> as the learned ones.</li></ul>
<h2>Exercises</h2>
[[ex:The window has the rows (−1, 0, 1), three times. It lies on a surface where all pixels are 0.7. What does it answer?||3 · (−0.7 + 0 + 0.7) = 0.]]
[[ex:A window of 5 by 5 wanders over a picture of 28 by 28 without leaving it. How many answers are there?||24 · 24 = 576.]]
[[ex:32 windows of 3 by 3, each with a threshold, for pictures with three colours. How many numbers have to be learned?||32 · (3 · 3 · 3 + 1) = 896.]]''',
discover=r'''
<h2>The question</h2>
<p>The network is right. But does it look where we look? And how little would one have to change until it is wrong?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Cover up:</b> we paint over one small field after the other and see how certain it still is.</li><li><b>Disturb:</b> each pixel becomes a little lighter or darker. Once by lot. Once always in the direction that hurts most, which one can calculate from the network itself.</li><li><b>Guess:</b> does it matter whether the same small change is random or aimed?</li></ol>
[[code:a3_3||Covering up, and aiming]]
<h2>Read the result carefully</h2>
<p>For this nine, two fields decide: where the loop closes. If one of them is covered, the network no longer sees a nine. All the others it can do without. This is a sensible place to look, but one only knows after having checked.</p>
<p>The lower table is the unpleasant part. A change of 3 steps out of 16 by lot does little: 88% stay right. The <b>same change, aimed</b>: 11%. That is about as good as guessing. In 2014 Ian Goodfellow and others showed this for large networks, where the change was so small that no person could see it. The network does not see like we do. It uses hints that we do not know about.</p>
<h2>Try to break it</h2>
<ul><li>Let the network learn with moved pictures as well. How far does the 55% rise?</li><li>Aim with the slope of this network, and test the vote on single pixels. Does the trick also work against a stranger?</li></ul>
<h2>Limits</h2>
<ul><li>Eight by eight pixels are tiny. Real pictures have millions.</li><li>1,200 examples are few. That is also why the windows do not win here by more.</li><li>To cover a field with white is a change of its own. Perhaps the network reacts to the hole and not to what is missing.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Look at a photo through a hole the size of a pea. How many places do you need until you know what it shows?</li><li>Look for a picture in which a person sees something that is not there. Would a window see it, too?</li><li>A model is to recognise skin diseases from photos. In which pictures did a ruler lie next to the spot, and why might that matter?</li></ol>''',
papers=["hubel1962","lecun1998","goodfellow2014"],film=F("The window that wanders"),quiz="")

L["d11"]=dict(
lead="What will happen next? And what will you like next? The first question is hard because the future is dark. The second one, because the forecast itself changes the answer.",
data=["co2.csv"],
understand=r'''
<h2>The best simple answer</h2>
<p>How warm will it be tomorrow? If you know nothing, say: as warm as today. How much ice cream will be sold in July? As much as last July. Such answers cost nothing. And any clever method must first of all <b>beat them</b>. Surprisingly often it does not.</p>
<p>A good forecast adds up what one can see: where the thing is now, where it is going, and what comes back each year. And it says how uncertain it is. The further ahead, the wider.</p>
<h2>People like you</h2>
<p>For a film, there is no yesterday. But there are other people. If you and I have given ten films the same marks, I may guess your eleventh. A machine does this for millions at once. It looks for a few <b>hidden tastes</b>: how much somebody likes it funny, dark, slow. It never learns these words. It only finds numbers that fit the marks.</p>
<h2>Eight worlds with the same songs</h2>
<p>In 2006 three sociologists let more than 14,000 people listen to 48 unknown songs. Some of them heard only the songs. The others also saw how often each song had been downloaded, and they were divided into <b>eight separate worlds</b>. In each world everything began at zero, with the same songs.</p>
<p>In each world other songs became hits. The very bad ones never did, but among the others chance decided at the beginning, and everybody followed. Whoever recommends what is popular <b>makes it popular</b>.</p>
[[sim:charts]]
<h2>Three things people get wrong</h2>
[[mis:The hit was the best song.||In another world, it would have been another one. Afterwards one always finds a reason.
A forecast is good if it came true.||Even a stopped clock is right twice a day. One has to look at many forecasts, and compare them with a simple one.
The machine knows my taste.||It knows what people clicked who clicked like you. That is something else.]]''',
master=r'''
<h2>Forecasts are tested forwards</h2>
<p>One must never check a forecast with what it has already seen. So stand in the year 1985, use only what was known then, and look at what came. Then move on by a month, and do it again.</p>
[[eq:\text{error}(h)=\frac1{m}\sum_{s}\bigl\vert\,\hat y_{s+h\mid s}-y_{s+h}\bigr\vert||The mean distance between what one said at the time s about the time s + h, and what came.]]
[[code:d11_1||Carbon dioxide, month by month]]
<p>One month ahead, “as in the last month” misses by 1.13. “As in the same month last year, plus the growth of the last year” misses only by <b>0.39</b>. This beats even the curve with a line and a wave, 0.58. But look further ahead: five years later it is 2.48 against 1.22. The growth of a single year is too jumpy to be stretched over five. <b>The best method depends on how far you want to look.</b></p>
<h2>Hidden tastes</h2>
[[eq:\hat r_{pf}=\mu+b_p+b_f+u_p\cdot v_f||The mean, how kindly the person judges, how good the film is, and how well the tastes of the person fit the film.]]
[[code:d11_2||300 people and 80 films]]
<p>Four of five ratings are missing. “How good is the film” helps a little. With two hidden tastes the error on the ratings that were kept back falls from 0.80 to <b>0.48</b>. With ten hidden tastes and hardly any brake, the known ratings are matched almost perfectly, 0.08, and the hidden ones as badly as at the beginning. We have built in two tastes, and the method finds the way back to two.</p>
<h2>What you must believe</h2>
<ul><li><b>Tomorrow obeys the same rules as yesterday.</b> Each forecast stands on this, and in a crisis it breaks.</li><li><b>What is missing is missing by chance.</b> In truth people rate what they have chosen themselves.</li><li><b>The recommendation does not change the taste.</b> But it does.</li></ul>
<h2>Exercises</h2>
[[ex:Last December 300 coats were sold, this November 220, last November 200. What do you say about this December?||This year is 10% above the last one: 330. Or simply 20 more: 320. Say which one, before you look.]]
[[ex:The mean is 3.2, you judge 0.4 more strictly than others, the film is 0.6 better than the mean, and your tastes (1, −0.5) meet the film (0.8, 0.4). What will you give?||3.2 − 0.4 + 0.6 + 0.8 − 0.2 = 4.0.]]
[[ex:A forecast is wrong by 5 on average, “as yesterday” by 4. What is it worth?||Nothing yet. The free answer is better.]]''',
discover=r'''
<h2>The question</h2>
<p>We build the experiment with the 48 songs, but with a truth that we know: song 48 is the best one. How much must people follow each other until the best song no longer wins?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Each person</b> is offered one song and takes it or not. Good songs are taken more often.</li><li><b>What is offered</b> depends on what others have taken: not at all, a little, in proportion, or more than that.</li><li><b>Measure three things:</b> how unequal the end is, how many different winners there are in 20 worlds, and how good the winner really is.</li></ol>
[[code:d11_3||48 songs, 20 worlds]]
<h2>Read the result carefully</h2>
<p>If nobody follows, the inequality is 0.24, and the winner is one of the very best, on average number 3. If people follow, it grows to 0.38, 0.68 and 0.88. In the last world, a few songs have nearly everything. And <b>13 different songs</b> lead in 20 worlds.</p>
<p>Look at the last column, too. The winner is still a good song, number 7 of 48 on average. Quality helps. But it does not decide. In a single world, the only one that we ever see, one cannot tell the two apart.</p>
<p>This matters for more than music. What is shown is clicked, what is clicked is shown. A machine that learns from clicks learns from <b>its own past</b>.</p>
<h2>Try to break it</h2>
<ul><li>Give each tenth person a song by lot. What does it cost, and what does one learn from it?</li><li>Begin with 100 invented downloads for the worst song. How long does this last?</li></ul>
<h2>Limits</h2>
<ul><li>Our people have no taste of their own. For real ones, there is no best song.</li><li>The carbon dioxide curve is unusually well-behaved. With share prices, “as today” is very hard to beat.</li><li>The 300 people were invented, with exactly two tastes. Nobody knows how many real ones there are.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Forecast each evening for two weeks how long you will sleep. Compare with “as yesterday” and with your mean.</li><li>Open a video site without being logged in, on two devices. Click differently three times. How far apart are the suggestions after ten minutes?</li><li>Look for a forecast for this year in a newspaper that is five years old. What came true, and what would the simple answer have been?</li></ol>''',
papers=["makridakis2018","koren2009","salganik2006"],film=F("The same songs, eight times"),quiz="")

L["d12"]=dict(
lead="In the laboratory the model was right in 92% of the cases. Then it met people. A mean says nothing about whom it hurts.",
data=[],
understand=r'''
<h2>The right answer to the wrong question</h2>
<p>In the United States, hospitals used a program to find patients who needed extra care. It worked well, one thought. In 2019 a team around Ziad Obermeyer looked more closely. Black patients who were given the same score as white ones were in fact clearly <b>more ill</b>.</p>
<p>Nobody had wanted that. The program did not even know anybody’s skin colour. But it had been asked to forecast <b>costs</b>, because costs are easy to count, and had been used as if they were <b>illness</b>. Less money had been spent on Black patients with the same illness. So the machine learned: they need less. It gave the right answer to the wrong question.</p>
<h2>Three ways to be hurt by a good mean</h2>
<ul><li><b>A small group vanishes.</b> 92% right for all together can mean 22% right for the few.</li><li><b>The world moves on.</b> The model has learned a mark that was only there in one hospital.</li><li><b>One limit for all</b> does not hit all in the same way.</li></ul>
<h2>What is fair?</h2>
<p>Two towns apply for loans. The score is honest in both. But in town B more people are poor. Is it fair to have the same limit for everybody? Or that honest people run the same risk of being refused in both towns? Or that “refused” means the same everywhere? Each of these sounds right. Try to get them all.</p>
[[sim:cutoffs]]
<p>As long as the towns differ, it does not work, except with a limit that hardly refuses anybody. This is not a fault of the program. It can be <b>proved</b>. So somebody has to choose, and to stand by the choice.</p>
<h2>Three things people get wrong</h2>
[[mis:If the model does not know the group, it cannot be unfair.||It knows the postcode, the school, the costs. The group is hidden in them.
A computer has no prejudices.||It has learned from what people did.
One only has to find the right measure of fairness.||There are several, all of them sensible, and they contradict each other.]]''',
master=r'''
<h2>Same score, same limit, unequal burden</h2>
[[eq:\text{FPR}=\frac{p}{1-p}\cdot\frac{1-\text{PPV}}{\text{PPV}}\cdot(1-\text{FNR})||FPR: how many honest people are refused. PPV: how many of the refused would really not have paid. FNR: how many who will not pay are accepted. If the share p differs between two groups, these three cannot all be equal, unless the forecast makes no mistakes.]]
[[code:d12_1||Two towns, one honest score]]
<p>The score keeps its word in both towns: of all with 30%, about 30% do not pay. With one limit for all, 9% of the honest people are refused in town A, but <b>34%</b> in town B. If one wants 9% in both, the limit in B must be 64%. Then “refused” means something else: in A 53% of the refused would not have paid, in B 75%. This is what Alexandra Chouldechova showed in 2017.</p>
<h2>The mark on the picture</h2>
[[code:d12_2||A model that learned the hospital]]
<p>With the mark, the model is right in 92% of the cases, without it only in 78%. Who would not take the better one? But in a new town it falls to 64%, and where the machines are exchanged to <b>36%</b>, worse than a coin. The model that knows only the lung stays at 77%. The last line shows that one could have noticed at home: a sick person in the small hospital was recognised only in 22% of the cases. There were few of them, so the mean kept quiet.</p>
<h2>What you must believe</h2>
<ul><li><b>What you forecast is what you mean.</b> Costs are not illness, arrests are not crimes, clicks are not joy.</li><li><b>The world in which it is used is the world in which it learned.</b></li><li><b>Every group is large enough</b> to be looked at on its own. If not, one must say so.</li></ul>
<h2>Exercises</h2>
[[ex:900 people belong to group A, 100 to B. The model is right for 95% of A and 40% of B. What does the mean say?||(855 + 40) / 1,000 = 89.5%.]]
[[ex:In a group, 20% do not pay. PPV is 50%, FNR is 60%. How many honest ones are refused?||0.2/0.8 · 0.5/0.5 · 0.4 = 10%.]]
[[ex:In the other group, 50% do not pay, with the same PPV and FNR. And now?||1 · 1 · 0.4 = 40%.]]''',
discover=r'''
<h2>The question</h2>
<p>Somebody is refused a loan and asks why. We want to give an honest answer. We know the model completely. So this should be easy. Is it?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Share out fairly:</b> begin with the usual person and put in the three values one after the other. How much does each one add? This depends on the order, so take the mean over all orders. Lloyd Shapley proposed this in 1953, for games.</li><li><b>Two models</b> that say the same for everybody, because two columns always move together.</li><li><b>Guess:</b> do both name the same culprit?</li></ol>
[[code:d12_3||Whose fault is it?]]
<h2>Read the result carefully</h2>
<p>The first line is neat. The person is 22 points below the usual one: income −8, debt −16, rent +2. The shares add up exactly.</p>
<p>Then comes the trouble. Model A and model B give the same number, 24, to this person, and in this world to <b>every</b> person. But A says: your income is to blame, −10. B says: your rent, −10. Both explanations are calculated correctly. They explain <b>the model</b>, and not the world. Whoever hears “it was the rent” and moves to a cheaper flat may be disappointed.</p>
<p>The last line gives another kind of answer: what would have to be different for a yes? Debt down by 2, or income up by 1.6. This is of more use to the person. But there are always several such answers, and somebody chooses which one is told.</p>
<p>Cynthia Rudin draws a strict conclusion from this: where much is at stake, take a model that one can read from the beginning, instead of explaining a dark one afterwards. For tables like this one, it is often just as good.</p>
<h2>Try to break it</h2>
<ul><li>Take another “usual person” as the beginning. Do the shares stay the same?</li><li>Let the bank earn on each good loan and lose on each bad one. Which limits would it choose by itself?</li></ul>
<h2>Limits</h2>
<ul><li>Our towns differ in one number only. Why one is poorer, the calculation does not ask. But the answer matters for what is just.</li><li>Whoever is refused never gets the chance to pay back. So one never learns about the mistakes in this group.</li><li>Statistics can show what a choice costs, and whom. Which one is right, it cannot say.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Your school wants to forecast who needs help. What would you count? What does this number leave out?</li><li>Find a decision about you that a program made. Whom could you ask for the reasons?</li><li>Divide the result of a test in your class into two groups. What does the mean hide?</li></ol>''',
papers=["obermeyer2019","chouldechova2017","rudin2019"],film=F("The good mean"),quiz="")

L["a6"]=dict(
lead="Only one task: say which character comes next. Nothing else. It is surprising what one has to know for that.",
data=["alice.txt"],
understand=r'''
<h2>A game in the evening</h2>
<p>Claude Shannon took a book from the shelf, covered a page and let his wife Mary guess the text, letter by letter. After “th” she guessed “e”. After “the ca” it was harder. For each letter he counted how many guesses she needed. From this he calculated in 1951 how much is really new in each letter of English: only about <b>one bit</b>. The rest one could have known.</p>
<p>To guess well, she had to know spelling. And grammar. And sometimes who was the murderer. The game is simple. To become really good at it, one would have to understand the book.</p>
<h2>The machine plays the same game</h2>
<p>A <b>language model</b> does nothing else. It reads, covers up what comes next, guesses, looks, and changes itself a little. This happens many billions of times. Afterwards one lets it write: it guesses the next piece, puts it down, and guesses again.</p>
<p>The simplest one only counts. It has read “Alice in Wonderland”. After “qu” there came mostly “i” and “e”. So that is what it writes.</p>
[[sim:parrot]]
<h2>Three things people get wrong</h2>
[[mis:It looks up the answer somewhere.||There is no text inside, only numbers. It produces what usually comes next, whether it is true or not.
It learns by heart, nothing else.||Some of it. But most of what it writes has never stood anywhere. Both happen, and one has to check.
It is only guessing, so it cannot know anything.||To guess the next word in a proof, it helps to follow the proof. How far this goes is an open question, and people argue about it.]]''',
master=r'''
<h2>How good is a guess?</h2>
[[eq:\text{loss}=-\frac1n\sum_{t}\log_2 P(x_t\mid x_{t-k},\dots,x_{t-1})||For each character: how surprised was the model by what really came? The mean, in bits. 0 means that it knew everything.]]
[[code:a6_1||Counting what comes next]]
<p>Look at the right column first. The text turns from noise into something that sounds like English, merely by looking back further. Now the numbers. In the book itself the loss keeps falling, down to 0.65 bits. In <b>new pages</b> it falls to 2.09, and then <b>rises</b> to 2.31. With seven characters nearly every piece is unique. The table knows the book by heart, and knows less about a new page.</p>
<h2>From the table to the network</h2>
<p>A table cannot see that “cat” and “cut” are built alike. A network can. It gives each character twelve numbers, and similar characters come to lie close to each other. Large models use whole pieces of words instead of letters, attention instead of our single layer, and instead of our 14,000 numbers many billions of them. The task and the measure of success stay the same.</p>
[[code:a6_2||A network guesses]]
<p>Read the last lines. Nobody has told the network what a vowel is. But the vowels have come together, because they behave alike. And honestly: after this short time it is worse than counting, 2.43 against 2.09. On one small book, counting is hard to beat.</p>
<h2>What you must believe</h2>
<ul><li><b>The next piece depends on the last ones.</b> What lies further back than the window does not exist.</li><li><b>New texts resemble the old ones.</b> A model that has read only “Alice” writes no contracts.</li><li><b>What is frequent is right.</b> For spelling this mostly holds. For facts it does not.</li></ul>
<h2>Exercises</h2>
[[ex:The model gives the letter that comes a chance of 1/8. How many bits is it surprised by?||3.]]
[[ex:For three characters it gave 1/2, 1/4 and 1. What is its loss?||(1 + 2 + 0) / 3 = 1 bit.]]
[[ex:A language has 33 characters. How large is the loss of a model that knows nothing?||log₂ 33 = 5.04 bits.]]''',
discover=r'''
<h2>The question</h2>
<p>Two questions which are also asked about the largest models. How much does it help to read more? And does it write, or does it copy?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>More text:</b> the same kind of model reads 1,000, 4,000, 16,000 characters and so on. It is tested on the same new pages.</li><li><b>Copying:</b> let it write 600 characters and cut them into pieces of 20. How many of them stand in the book word for word?</li><li><b>Guess:</b> does the loss fall by the same amount each time the text becomes four times as long?</li></ol>
[[code:a6_3||More to read, and what is copied]]
<h2>Read the result carefully</h2>
<p>With each step to four times as much text the loss falls by about half a bit: 3.98, 3.55, 3.05, 2.46. No end is in sight, but each step costs four times as much as the one before. For large networks Jared Kaplan and others found such smooth curves in 2020, across many sizes. That is why so much money was put into larger models. But such a curve only says how the loss falls. It does not say <b>what</b> the model will be able to do.</p>
<p>The lower table: with 2 or 4 characters nothing is copied. With 7 it is 9%, with 10 it is 33%, with 14 already <b>86%</b>. And here lies the difficulty: these texts <b>read best</b>. The better it sounds, the more one should ask where it comes from.</p>
<h2>Try to break it</h2>
<ul><li>Let the model read the whole book twice, one after the other. What happens to the loss in the book, and in new pages?</li><li>Test it on another English text, a newspaper article. How many bits does it lose?</li></ul>
<h2>Limits</h2>
<ul><li>A book of 142,000 characters is tiny. Large models have read millions of times as much.</li><li>Large networks copy less than such a table, but they do it, mostly with texts that they have seen often.</li><li>Guessing the next word is only the first part. How a machine that continues texts becomes one that answers questions is the subject of the next lesson.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Play Shannon’s game with somebody. Count the guesses for 50 letters. Where does it become hard: at the beginning or at the end of a word?</li><li>Use the word suggestions on your phone and always take the middle one. After how many words does it go round in circles?</li><li>Ask a chat program for the source of a quotation, and check it yourself.</li></ol>''',
papers=["shannon1951","kaplan2020","brown2020"],film=F("What comes next?"),quiz="")
