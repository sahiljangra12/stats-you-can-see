"""The remaining lessons, fourth part: large numbers, hypotheses, cleaning, ideas, tables. Same form as lessons6.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts6.py
L["s4"]=dict(
lead="One throw can be anything. A thousand throws can hardly surprise you. Between the two lies a simple rule, and whoever does not know it finds causes where there are only small numbers.",
data=[],
understand=r'''
<h2>The healthiest places in the country</h2>
<p>Make a list of all counties of a large country, and sort them by how often a rare illness occurs. At the top, with the lowest rates, you find mostly small rural counties. Clean air, you think. Fresh food. A quiet life.</p>
<p>Now look at the other end, at the highest rates. There too are mostly small rural counties. So is it poor care after all? Neither. In a small county one single case makes the rate jump. The large ones cannot jump, and so they stand in the middle.</p>
[[sim:funnel]]
<h2>The crowd becomes calm</h2>
<p>If you throw a coin ten times, seven heads are nothing special. If you throw it a million times, the share of heads is 50% almost to the digit. This is the <b>law of large numbers</b>: the mean of many values settles at the expected value.</p>
<p>Careful, though. Chance does not pay back. After a million throws there may well be 800 heads too few. That is just very little, compared with a million. The surplus does not disappear. It is diluted.</p>
<h2>And it always takes the same shape</h2>
<p>How do the means scatter? Here something astonishing happens. Take waiting times, or dice, or yes and no. The single values can have any shape. The means of many of them always form the same <b>bell curve</b>. This is the <b>central limit theorem</b>, and it is the reason why one can say how sure one is without knowing everything about the things themselves.</p>
<h2>Three things people get wrong</h2>
[[mis:After five times red, black is due.||The wheel has no memory. Its balance comes from the many throws that follow, and not from a correction.
The best and the worst are the most interesting.||In a list with small and large groups, the ends are mostly the small ones.
Twice as many data, twice as exact.||Four times as many for half the scatter.]]''',
master=r'''
<h2>The square root</h2>
<p>Variances of independent values add up. So the sum of n values has the variance $n\sigma^2$, and the mean, which is the sum divided by n, has $\sigma^2/n$. Take the root:</p>
[[eq:\operatorname{SD}(\bar X)=\frac{\sigma}{\sqrt n}||The mean of n values scatters less than a single one, by the square root of n.]]
[[code:s4_1||Dice, and a million coins]]
<p>Look at the last table. The share comes closer and closer to 50%. The surplus grows all the same: −2, then −29, then −844.</p>
<h2>The bell</h2>
[[eq:\frac{\bar X-\mu}{\sigma/\sqrt n}\ \longrightarrow\ N(0,1)||Take the distance from the true value, measured in its own scatter. For large n it follows the standard bell curve, whatever the single values look like.]]
[[code:s4_2||Four strange shapes, and what becomes of them]]
<p>Read the rows from left to right. Waiting times are bell-shaped after a hundred. The event that is rare, one in a hundred, needs far more than a thousand to lose its lopsidedness. The rule of thumb “30 are enough” is only true for well-behaved values. And the last row never arrives: these values have no mean, and the average of a thousand is as wild as a single one.</p>
<h2>What you must believe</h2>
<ul><li><b>The values are independent.</b> A thousand answers from one village are not a thousand facts.</li><li><b>There is a variance.</b> With losses from earthquakes, or with wealth, one single value can outweigh all the others.</li><li><b>Large repairs chance, and nothing else.</b> A crooked question asked a million times gives a very exact wrong answer.</li></ul>
<h2>Exercises</h2>
[[ex:Weights scatter by 12 kg. How much does the mean of 36 people scatter?||12 / 6 = 2 kg.]]
[[ex:A poll of 1,000 people has a standard error of 1.6 points. How many people do you need for 0.8?||Four times as many: 4,000.]]
[[ex:In one hospital 15 children are born each day, in another 45. In which are there more days with over 60% boys?||In the small one. Its share jumps more, by the root of 3.]]''',
discover=r'''
<h2>The question</h2>
<p>Can a map full of differences arise if there are none? We build a country with 3,000 counties. Everybody everywhere has exactly the same risk. Only the counties differ in size. Then we make the list.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is compared?</b> Cases per 100,000 people and year, counted over ten years.</li><li><b>What is a fair measure of strangeness?</b> The distance from the expected number, divided by its scatter, and not the rate itself.</li><li><b>Guess:</b> how high is the highest rate, if the truth is 10?</li></ol>
[[code:s4_3||3,000 counties with the same risk]]
<h2>Read the result carefully</h2>
<p>The hundred lowest rates lie between 0 and 4.3, and the hundred highest between 16 and 55. These counties have about 3,000 inhabitants. The hundred largest, with almost half a million, all lie close to the truth. On a map one would see healthy valleys and sick ones, and all of it would be chance.</p>
<p>Measured fairly, only 4.5% of the counties lie outside of two standard errors, as chance demands. One is 5.8 away, and that should make you curious. It is a tiny place in which 0.3 cases were expected and a few came. With such small numbers the bell curve does not hold yet. Before you raise the alarm, count with the Poisson distribution.</p>
<h2>Try to break it</h2>
<ul><li>Count for 100 years instead of 10. What becomes of the two ends of the list?</li><li>Make one county really dangerous, with three times the risk. How large must it be so that you notice?</li></ul>
<h2>Limits</h2>
<ul><li>Our country is invented. The statistician Howard Wainer shows real ones: cancer in American counties, small schools, traffic in cities.</li><li>That small numbers scatter does not mean that small places are never special. It means that one needs other evidence.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a ranking of schools, hospitals or cities. How large are the first ten and the last ten?</li><li>Throw a coin 200 times. Write down the share and the surplus after 10, 50, 100 and 200.</li><li>Look at products with 5.0 stars. How many ratings do they have?</li></ol>''',
papers=["wainer2007","tversky1971"],film=F("The healthiest places"),quiz="")

L["r2"]=dict(
lead="Everybody wonders. A hypothesis begins when you wonder so exactly that the world could contradict you. The best teacher of this art was a horse.",
data=[],
understand=r'''
<h2>Berlin, 1904</h2>
<p>A horse named Hans could count. He added, he read, he knew the calendar. He answered by tapping his hoof. His owner, a retired teacher, asked for no money. A commission with a circus director and scientists watched, and found no trick.</p>
<p>“Can animals think?” That is a wonderful question, and one cannot do anything with it. The psychologist Oskar Pfungst asked a smaller one: <b>does Hans still know the answer when nobody around him knows it?</b></p>
<p>If the questioner knew the solution, Hans was right in 41 of 42 cases when he read numbers. If the questioner did not know it, in 4 of 49. If he could not see the questioner, almost all his knowledge was gone.</p>
[[sim:hans]]
<p>Hans could not count. He could do something no one had thought of: he saw how people tense up while they count along, and how they relax at the right number, by a hair’s breadth. Not even they themselves knew.</p>
<h2>From a wonder to a hypothesis</h2>
<ul><li><b>Wonder.</b> What is strange here?</li><li><b>Read.</b> Who has asked before? Where does their knowledge end? This edge is called a gap.</li><li><b>Narrow.</b> For whom, when, compared with what, measured how?</li><li><b>Commit.</b> “If I am right, we will see this. If I am wrong, we will see that.”</li></ul>
<h2>Three things people get wrong</h2>
[[mis:A hypothesis is a guess.||It is a guess that forbids something.
Nobody has studied it, so it is a gap.||Perhaps nobody needs it. A gap is worth filling if something depends on the answer.
First the data, then the hypothesis.||Then it always fits. Write it down before you look.]]''',
master=r'''
<h2>The parts of a sharp question</h2>
[[table:The same wonder, twice||Part|Vague|Sharp||who|animals|this horse||what is changed|circumstances|whether the questioner knows the answer||what is compared|nothing|the same tasks with a questioner who knows||what is measured|intelligence|right answers out of 31||what would refute it|nothing|as many right answers without knowledge as with it]]
<h2>The hypothesis and its opponent</h2>
[[eq:H_0:\ p=\tfrac1{10}\qquad\text{against}\qquad H_1:\ p>\tfrac1{10}||The opponent says: without help, Hans only hits by chance, say once in ten. The claim says: more often.]]
[[eq:P(X\ge k)=\sum_{i=k}^{n}\binom ni p^i(1-p)^{n-i}||How often would pure guessing be at least as good as this?]]
[[code:r2_1||Pfungst’s tests, counted again]]
<p>With knowledge, 29 of 31 sums: impossible by guessing. Without knowledge, 3 of 31: guessing does at least as well in 61% of the cases. The horse’s talent has vanished, and nothing was changed but the knowledge of a human being.</p>
<h2>Rivals</h2>
<p>One explanation is no explanation. Write down all of them, and let each say what it expects <b>in every situation</b>.</p>
[[code:r2_2||Four explanations before the same table]]
<p>Two of them predict exactly the same: a secret sign given on purpose, and a movement that nobody knows about. Here no further row of the same table helps. It takes a new situation. Pfungst was right about strangers, too: Hans also answered to people who knew no sign and wanted to give none.</p>
<h2>What you must believe</h2>
<ul><li><b>The measure means what you say.</b> Taps of a hoof are not thoughts.</li><li><b>Only one thing was changed.</b></li><li><b>It was enough.</b> With three trials nobody can refute anything.</li></ul>
<h2>Exercises</h2>
[[ex:Turn “Does music help with learning?” into a sharp question.||For example: do students remember more of 30 words after a day if they learned them with quiet piano music rather than in silence, with the order drawn by lot?]]
[[ex:Guessing hits once in ten. How likely are two right answers out of two by guessing?||0.1 · 0.1 = 1%.]]
[[ex:Two explanations both predict a rise. The measurement shows a rise. What have you learned about which one is right?||Nothing. Look for a situation in which they disagree.]]''',
discover=r'''
<h2>The question</h2>
<p>How many trials does a hypothesis need before it can lose? And what happens if one looks for the talent only after the tests?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>When do we say “that is no longer guessing”?</b> If guessing would do as well in fewer than 5% of the cases.</li><li><b>What should be found?</b> A horse that knows a lot (90%), and one that knows a little (30%).</li><li><b>Guess:</b> are ten trials enough for the second one?</li></ol>
[[code:r2_3||So many trials, and twenty talents]]
<h2>Read the result carefully</h2>
<p>For the great talent three trials do. The small one is found with ten trials in only 35% of the cases. You would report “no effect” in two of three cases, although there is one. So the number of trials belongs to the hypothesis. It has to be chosen before the start.</p>
<p>The last line is a warning. A horse that only guesses, and is tested in twenty subjects, shows a “talent” in at least one of them in 59% of the cases. Whoever reports only this one has not lied about any number.</p>
<h2>Try to break it</h2>
<ul><li>Change the chance of guessing from 0.1 to 0.5, as with yes and no. How many trials do you need now?</li><li>Demand 1% instead of 5%. What does it cost?</li></ul>
<h2>Limits</h2>
<ul><li>“One in ten” is our assumption for guessing. For adding, the chance depends on which numbers the horse likes to tap.</li><li>Pfungst’s whole report can be read freely at Project Gutenberg. There he also describes trials that he could not decide.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down three things that you have wondered about this week. Turn one of them into “if I am right, then …, if I am wrong, then …”.</li><li>Find in a newspaper a study in which the testers knew who belonged to which group. What could they have revealed?</li><li>Search for your question in a library of papers for one hour. Where does the knowledge end?</li></ol>''',
papers=["samhita2013","lapuschkin2019","platt1964"],film=F("The horse that could count"),quiz="")

L["d2"]=dict(
lead="Data do not lie there and wait. Somebody typed them, a program changed them, a sheet got lost. Cleaning means finding out what happened, and never pretending to know what you do not know.",
data=["countries_2022.csv"],
understand=r'''
<h2>The gene that became a date</h2>
<p>There is a gene called SEPT2. Type its name into a spreadsheet, and out of kindness the program turns it into the second of September. Nobody notices. The table is published, and others calculate with it.</p>
<p>In 2016 three researchers searched through the tables of thousands of papers on genetics. In about one in five papers with such lists, names had become dates or numbers. Five years later a better search found them in almost one in three. In the end it was not the spreadsheets that changed. It was the genes. SEPT1 is now called SEPTIN1.</p>
<h2>Look first, then repair</h2>
<ul><li><b>Forms.</b> “Berlin”, “berlin” and “Berlin ” with a space are three places for a computer.</li><li><b>Codes.</b> Somebody wrote −99 where nothing was measured. The computer takes it for a number.</li><li><b>Units.</b> Metres and centimetres, pounds and kilos, in one column.</li><li><b>Twins.</b> The same person twice. Or two people with the same name.</li><li><b>Holes.</b> What is missing, and above all: <b>why?</b></li></ul>
[[sim:holes]]
<h2>Three rules</h2>
<p><b>Never change the original.</b> Work on a copy, with a program, so that everything can be repeated. <b>Write down every change,</b> with the reason. And <b>leave open what is open.</b> An honest hole is better than an invented number.</p>
<h2>Three things people get wrong</h2>
[[mis:Missing values are replaced by the mean.||Then the data look tidier than the world is. The spread shrinks, and connections become weaker.
Rows with holes are simply deleted.||That is only harmless if the holes are there by chance. They hardly ever are.
Cleaning is the boring part before the real work.||It is where you learn what your data really are.]]''',
master=r'''
<h2>A table as it arrives</h2>
[[code:d2_1||Eight rows, and hardly one is right]]
<p>Seven different places, and there are two. A mean of 0.66, and no real value lies near it. No error message appeared.</p>
<h2>Repair with a logbook</h2>
[[code:d2_2||Nine changes, each with its reason]]
<p>Notice what the program does <b>not</b> do. It does not turn “1-Mar” into MARCH1, because another gene ends up as the same date. It does not turn 72 into 7.2. It marks them, and somebody asks the laboratory.</p>
<h2>Three kinds of holes</h2>
[[table:Why is it missing?||Kind|Example|What happens if you drop the rows||by pure chance|a glass broke|you lose precision, nothing else||because of something you know|small countries report less|a bias that can be corrected with what you know||because of the value itself|people with high incomes do not answer|a bias that the data cannot show you]]
[[eq:\text{Var}(\text{filled})\approx(1-m)\,\text{Var}(\text{true})||If you fill a share m with the mean, the variance shrinks by just this share. You have added rows without any scatter.]]
<h2>What you must believe</h2>
<ul><li><b>You know the reason for the holes,</b> or at least you have asked for it.</li><li><b>Your rule is written down,</b> and somebody else would get the same table.</li><li><b>The result does not hang on one repair.</b> Calculate it both ways, and say so.</li></ul>
<h2>Exercises</h2>
[[ex:Ten values have the variance 25. Another ten are missing and are filled with the mean. What is the variance now?||About half of it, 12.5. The sum of the squares stays the same, for twice as many rows.]]
[[ex:In a column of ages you find 23, 41, 199, 35, 0. What do you do?||199 is impossible: mark it, look for the source (1.99? 19?). 0 may be a baby or “not given”. Do not guess.]]
[[ex:Two lists are joined by name. Which two mistakes can happen?||One person with two spellings stays apart, and two people with the same name are melted into one.]]''',
discover=r'''
<h2>The question</h2>
<p>Our own table of 218 countries and areas has holes. For 54 of them there is no income per person. Is it harmless to drop them? And which repair does the least damage?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Who is missing?</b> Compare the size of those with and without a number.</li><li><b>How can one judge a repair</b> if the truth is unknown? Hide values that we do know, in the same way, and see what comes back.</li><li><b>Guess:</b> which measure suffers most: the mean, the spread or the correlation?</li></ol>
[[code:d2_3||Who is missing, and what a repair does]]
<h2>Read the result carefully</h2>
<p>Countries with a number have 11 million inhabitants in the middle, those without only 124 thousand. The holes are not chance. Small islands are missing, and with Sudan, Somalia and South Sudan countries at war.</p>
<p>Filled with the mean, the correlation with CO₂ falls from 0.91 to 0.76. A real connection has been watered down by tidiness. Filled with a line, it rises to 0.93, stronger than the truth, because the invented points lie exactly on the line. Only the last row, a line with honest noise, brings back the mean, the spread and the correlation.</p>
<h2>Try to break it</h2>
<ul><li>Hide the 54 richest instead of the 54 smallest. Which repair still helps?</li><li>Repeat the last repair with ten different seeds. How much do the results differ? This is the uncertainty that a single filled table hides.</li></ul>
<h2>Limits</h2>
<ul><li>We hid values by a rule that we knew. In real data one does not know it.</li><li>Incomes are compared as logarithms here, so a mean of 4 stands for 10,000 dollars.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a list that you keep yourself, such as contacts or expenses. How many spellings of the same thing do you find?</li><li>In a public table find out how “not known” is written. Is it explained anywhere?</li><li>Write the logbook of a repair so that a stranger could undo it.</li></ol>''',
papers=["ziemann2016","abeysooriya2021"],film=F("The gene that became a date"),quiz="")

L["t5"]=dict(
lead="Nobody can order a good idea. But one can live in such a way that they come more often, and learn to recognise the few among them that are worth years of work.",
data=[],
understand=r'''
<h2>Two coasts</h2>
<p>Look at a map of the Atlantic. Brazil has a bulge, and Africa has a bay, and one would fit into the other. Many people had seen this. Most of them smiled and turned the page.</p>
<p>Alfred Wegener, who studied the weather, did not turn the page. He asked: if they were once together, what else would have to be true? And he read outside of his own field, about fossils, about rocks, about the traces of old ice. In 1912 he spoke in public about his idea that continents wander. Most experts laughed. He could not say what moves them, and the answer he offered was wrong.</p>
[[sim:drift]]
<h2>Where ideas come from</h2>
<ul><li><b>From something that does not fit.</b> Collect what surprises you. Write it down on the same day.</li><li><b>From the neighbouring field.</b> What is an old tool there may be a new one here.</li><li><b>From turning it round.</b> What if the opposite were true? What if the constant were changing?</li><li><b>From many attempts.</b> Whoever has only one idea falls in love with it.</li></ul>
<h2>From an idea to one worth testing</h2>
<p>A good idea explains what we know. An idea worth testing demands something that <b>nobody has seen yet</b>. If the sea floor grows in the middle of the ocean, the rock there must carry stripes: magnetised one way, then the other, and the same on the left and on the right. In 1963 Fred Vine and Drummond Matthews explained exactly such stripes. From then on hardly anyone laughed.</p>
<h2>Three things people get wrong</h2>
[[mis:Creative people wait for the flash.||They work on many things, and notice when one of them flashes.
Experts laughed, so he was a genius.||Experts laugh at many ideas, and most of those are wrong. What counts is what the idea can show.
In a brainstorm the critics must be kept quiet, and then the best idea wins.||Having ideas and judging them are two different kinds of work. Do both, one after the other.]]''',
master=r'''
<h2>From “it looks like it” to a number</h2>
<p>A flat map deceives, because it stretches the north and the south. On the globe every movement of a continent is a turn around some axis. So there are three numbers to find: where the axis comes out, and by how much to turn.</p>
[[eq:v'=v\cos\theta+(k\times v)\sin\theta+k\,(k\cdot v)(1-\cos\theta)||Turn the point v around the axis k by the angle θ. This is how one moves a continent on a sphere.]]
[[code:t5_1||Push Brazil back to Africa]]
<p>Try 12,800 turns and keep the best. Two coasts that are 4,400 km apart today meet with an average gap of about 100 km. In 1965 Edward Bullard and two colleagues did this with one of the first computers, along the edge of the continental shelf instead of the beach. That edge fits better still.</p>
<h2>What the idea forbids</h2>
[[code:t5_2||Stripes on the floor of the sea]]
<p>The measured profile is full of noise. But if one folds it in the middle, left and right agree. And from the known dates at which the magnetism turned round, one gets the speed: about as fast as a fingernail grows, or somewhat slower. That gives the ocean an age of roughly 200 million years, and rocks and fossils can be asked whether this is right.</p>
<h2>What you must believe</h2>
<ul><li><b>The new fact was really not known</b> when the idea was formed. Otherwise it is only an explanation.</li><li><b>There were rivals.</b> A land bridge that has sunk also explains fossils. It does not explain stripes.</li><li><b>You would have given it up</b> if the stripes had not been the same on both sides.</li></ul>
<h2>Exercises</h2>
[[ex:The Atlantic is 5,000 km wide and grows by 2.5 cm a year. How old is it?||5,000 km = 500,000,000 cm. Divided by 2.5 this is 200 million years.]]
[[ex:Your idea: “People buy more umbrellas when it rains.” Why is it no idea worth testing, and how could it become one?||Everybody knows it, and nothing depends on it. Better: do they also buy more on the dry day after a rainy week?]]
[[ex:One field knows 40 tools, another one 40 others. How many pairs are there across the border?||40 · 40 = 1,600, about as many as within both fields together.]]''',
discover=r'''
<h2>The question</h2>
<p>Is it better to have many ideas, or to judge them well? Let us play it through: each idea has a worth, which nobody can see. We guess, and work on the one that looks best.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>How is worth distributed?</b> A few ideas are worth very much, and most of them little.</li><li><b>What is a poor judge?</b> Somebody whose guess is often off by a factor of four or five.</li><li><b>Guess:</b> what brings more: ten times as many ideas, or a better judgement?</li></ol>
[[code:t5_3||Many ideas, good judgement]]
<h2>Read the result carefully</h2>
<p>With one idea, judgement does not help: there is nothing to choose from. With ten ideas even a poor judge does more than twice as well. The good judge, with ten ideas, does better than the poor one with thirty. So the two belong together: quantity gives judgement something to do.</p>
<p>The last line is why people should talk across borders. Between two fields there are as many pairs of tools as within both together, and far fewer people have looked at them.</p>
<h2>Try to break it</h2>
<ul><li>Let each further idea be a little worse than the one before. When should you stop collecting?</li><li>Make both judges like only ideas that are similar to old ones. What happens to the very good ones?</li></ul>
<h2>Limits</h2>
<ul><li>The numbers are invented. Research about careers finds that those with the most successes also had the most failures. How far this holds is debated.</li><li>Real ideas change while one works on them. In the game they are fixed.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Keep a page for a month with things that do not fit. Read it at the end. Which one would not let go of you?</li><li>Explain your problem to someone from a quite different field. Write down their first question.</li><li>Take an idea of yours and write down one thing that must be true if it is right, and that nobody has looked at.</li></ol>''',
papers=["vine1963","bullard1965","simonton1997"],film=F("Two coasts"),quiz="")

L["e1"]=dict(
lead="If a fact is written down in two places, sooner or later the two places will disagree. Good tables are built so that this cannot happen.",
data=[],
understand=r'''
<h2>Where does Ada live?</h2>
<p>A shop keeps a list of its orders. In each row stand the number, the customer, her street, the article and the price. That is practical, because everything can be seen at once.</p>
<p>Then Ada moves. Somebody corrects her street, in one row. In the two others the old one stays. Now ask the list where Ada lives. It gives two answers, and it does not blush.</p>
<h2>Three ways to break a table</h2>
<ul><li><b>Change.</b> A fact stands in many rows, and one is forgotten.</li><li><b>Delete.</b> Emil cancels his only order, and with it his address disappears.</li><li><b>Insert.</b> A new shelf has a price, but nobody has bought it yet. There is no row for it.</li></ul>
[[sim:onefact]]
<h2>One fact, one place</h2>
<p>The cure sounds simple. Make one table for each <b>kind of thing</b>: customers, articles, orders. Each thing gets a number that never changes. Where you need the thing, write down only its number. If Ada moves, one single cell is changed, and every order knows it at once.</p>
<p>It is like in a library. The shelf mark is written in many places. The book stands in one.</p>
<h2>Three things people get wrong</h2>
[[mis:More tables make it more complicated.||More tables, and fewer places in which something can be wrong. The computer puts them together when you ask.
We will simply be careful.||Then one day somebody is in a hurry. A rule that the database defends does not get tired.
The name is a good number.||Names change, and two people can share one. A number of its own does neither.]]''',
master=r'''
<h2>What decides what?</h2>
[[eq:\text{customer}\to\text{street}||If two rows have the same customer, they must have the same street. One says: the customer determines the street.]]
<p>The <b>key</b> of a table is what determines the whole row. Trouble arises whenever something determines a part of the row without being the key. Then the fact is repeated as often as this something appears.</p>
[[code:e1_1||Three accidents with one table]]
<h2>The normal forms, in one sentence</h2>
<p>Every column should state a fact about the key, about the whole key, and about nothing else.</p>
[[table:Step by step||Form|Rule|What goes wrong otherwise||first|one value in each cell|“lamp, chair, chair” cannot be counted||second|about the whole key|the price depends on the article alone, and not on order and article||third|about nothing but the key|the street depends on the customer, and not on the order]]
[[code:e1_2||Let the computer look for facts stored twice]]
<p>Read the list with care. “price → item” is true in these six rows, and it is an accident. Tomorrow a second article may cost 30. Data can only show which rules are <b>not</b> true. Which ones shall hold is decided by the world, and you have to ask someone who knows it.</p>
<h2>What you must believe</h2>
<ul><li><b>You know which rules the world follows.</b> Can a customer have two addresses? Ask before you draw.</li><li><b>Sometimes a copy is a fact of its own.</b> The price on the day of the order belongs to the order. If the article becomes dearer, old bills must not change.</li><li><b>Reading is cheap enough.</b> For large reports one builds copies on purpose. Then a program must keep them right.</li></ul>
<h2>Exercises</h2>
[[ex:A table holds: student, course, room of the course, mark. What is the key, and which column stands in the wrong place?||Student and course together. The room depends on the course alone, so it belongs into a table of courses.]]
[[ex:5 customers with 40 orders each, all with the address in the row. One moves. How many cells have to be changed, and how many with a table of customers?||40, and 1.]]
[[ex:Why does a line of an order need two numbers as its key?||An order has several articles, and an article appears in several orders. Only both together find one line.]]''',
discover=r'''
<h2>The question</h2>
<p>If we cut one table into four, is something lost? And can the database itself refuse nonsense, even if a tired person types it?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What does “nothing lost” mean?</b> Joined together again, the four tables give exactly the old rows, no more and no fewer.</li><li><b>What shall be refused?</b> An order from nobody, two articles with one name, a negative number, a customer who disappears while his orders remain.</li><li><b>Guess:</b> how many of these four attempts get through?</li></ol>
[[code:e1_3||Four tables, and a database that says no]]
<h2>Read the result carefully</h2>
<p>The old table comes back completely. When Ada moves, one row is changed, and both her orders show the new street. And all four attempts are refused, each with its reason. No program had to check anything. The rule stands where the data are.</p>
<p>Look at the last refusal. One may think it is a nuisance that Emil cannot be deleted. But what shall his orders say? The database does not answer this. It forces you to.</p>
<h2>Try to break it</h2>
<ul><li>Leave out the line <code>PRAGMA foreign_keys = ON</code>. Which of the four attempts now gets through? SQLite does not check these links unless it is told to.</li><li>The lamp now costs 35. What do the old orders say? Add the price of the day to the table of lines.</li></ul>
<h2>Limits</h2>
<ul><li>Six rows are a toy. With millions of rows the joining takes work, and one needs an index.</li><li>Good tables prevent contradictions. They do not prevent a wrong address that is stored exactly once.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a spreadsheet that you or your team use. Which fact stands in it more than once? Do all copies agree?</li><li>Draw the tables for a library: books, copies, readers, loans. What is the key of each?</li><li>Find one case in which a copy is right, because the past must not change.</li></ol>''',
papers=["kent1983","codd1970"],film=F("Where does Ada live?"),quiz="")
