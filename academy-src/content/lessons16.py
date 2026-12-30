"""The remaining lessons, thirteenth part: software, storage, containers, policy and markets, explaining and answering. Same form as lessons15.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts15.py
L["c2"]=dict(
lead="The same numbers, the same question, two programs. Two answers. Which one has made a mistake?",
data=["penguins.csv","gapminder.csv"],
understand=r'''
<h2>Half past seven</h2>
<p>“We meet at half eight,” says an Englishman, and means 8:30. A German says “halb acht” and means 7:30. Neither of them is wrong. They have only <b>agreed on something different</b>, a long time ago, and have forgotten that it was an agreement.</p>
<p>It is the same with programs. What is the lower quarter of ten numbers? It lies somewhere between the second and the third one. Where exactly, nobody has laid down. A study from 1996 found <b>nine</b> ways in use. Every program has chosen one, and it does not say which.</p>
[[sim:quartile]]
<h2>Who is who?</h2>
<ul><li><b>R</b> was built by statisticians, for statistics. It is free, and new methods mostly appear here first.</li><li><b>Python</b> is a language for everything, with good boxes for data.</li><li><b>Excel</b> is on nearly every computer. One sees all the numbers, but not what has been done to them.</li><li><b>Stata</b> is at home in economics and public health, <b>SPSS</b> in psychology and social science.</li><li><b>Julia</b> is young and quick. It is used where much has to be calculated.</li></ul>
<p>The question “which one is the best?” is less important than another one: <b>can somebody see afterwards what you have done?</b> Whoever has clicked through menus has left no trace. Whoever has written a program has.</p>
<h2>Three things people get wrong</h2>
[[mis:If two programs give different numbers, one of them has a bug.||Mostly they have answered two different questions, and both correctly.
The program has not complained, so everything is fine.||It does not know what you meant. It only knows what you typed.
Whoever knows the program knows statistics.||Whoever knows the question can learn a new program in a week.]]''',
master=r'''
<h2>Ten numbers</h2>
[[code:c2_1||Four agreements]]
<p>The upper quarter of the same ten numbers is 19, 21 or 24.25. The spread is 16.985 or 16.114, depending on whether one divides by n − 1 or by n. And 2.5 becomes 2 or 3.</p>
<p>The last line is the dangerous one. One person has not told her age. For Stata a gap counts as <b>larger than any number</b>. So she is counted among those older than 65, silently. It is written in the manual. But one has to know that one should look.</p>
<h2>The same model</h2>
[[code:c2_2||Island or species?]]
<p>Three hundred and thirty-three penguins, and a model with island, species and sex. How much does the island explain? If R takes the island first, F is <b>415</b>. If it takes the species first, F is <b>0.0</b>. SPSS and Stata say 0.1.</p>
<p>The reason: on some islands live other species than on the others. What both explain together gets the one that is asked first. In R, <code>anova()</code> goes one after the other, in SPSS each one comes last. The question “does the island matter?” is therefore two questions: on its own, or <b>beyond what the species already says</b>?</p>
<p>The second example shows how large this can be. Two countries against thirty: with equal spreads assumed, t is 1.43, and nobody would have noticed anything. Without this assumption it is <b>4.10</b>. Stata assumes it if one does not say otherwise, R does not.</p>
<h2>In five languages</h2>
<p>The same test, as one would write it. These lines are only shown here, they do not run on this page.</p>
<pre class="sq"><code>R       t.test(life ~ continent, data = d)                       # Welch
Stata   ttest life, by(continent) unequal                        // without "unequal": equal spreads
SPSS    T-TEST GROUPS=continent(1 2) /VARIABLES=life.            * prints both rows
Excel   =T.TEST(A2:A31, B2:B3, 2, 3)                             the last 3 means: unequal
Julia   using HypothesisTests; UnequalVarianceTTest(x, y)</code></pre>
<h2>What you must believe</h2>
<ul><li><b>You have read the page of the manual</b> that belongs to your function. It is always there.</li><li><b>The version is written down.</b> Agreements change, too.</li></ul>
<h2>Exercises</h2>
[[ex:Numbers 1, 2, 3, 4. R puts the lower quarter at position (n − 1) · 0.25 + 1. What comes out?||Position 1.75, so 1.75.]]
[[ex:SPSS takes position (n + 1) · 0.25. What comes out for the same numbers?||Position 1.25, so 1.25.]]
[[ex:The variance with n − 1 is 10, and n = 5. How large is it with n?||10 · 4/5 = 8.]]''',
discover=r'''
<h2>The question</h2>
<p>A list with genes, codes and long numbers is opened in a spreadsheet and saved again. Nobody has changed anything. Is it still the same list?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>We copy the helpfulness:</b> what looks like a date becomes a date, what looks like a number becomes a number. That is what spreadsheets have done by default for decades.</li><li><b>Fifteen cells</b> with things that really occur: gene names, item codes, barcodes, identification numbers.</li><li><b>Guess</b> how many of them survive.</li></ol>
[[code:c2_3||The helpful program]]
<h2>Read the result carefully</h2>
<p>Eleven of fifteen cells have changed. The gene SEPT2 has become the 2nd of September, the code 00713 has lost its zeros, 1E5 has become a hundred thousand, and the last digits of the long numbers are now zeros. There was no message. And one cannot go back, because 2-Sep could have been anything.</p>
<p>This is not invented. In 2016 Mark Ziemann and his colleagues looked at the tables that belong to papers about genes. In about <b>one of five</b> papers with such lists, gene names had been turned into dates. In 2020 the committee for gene names gave in and renamed the genes: SEPT2 is now called SEPTIN2. It was easier to change biology than the habits of a program.</p>
<h2>Try to break it</h2>
<ul><li>Read the file again and compare each cell with the original. How long does the check have to be? One line?</li><li>In the first program, take 1,000 numbers in place of ten. How far apart are the quarters now?</li><li>Put the sex first in the penguin model. Which numbers change, and which do not?</li></ul>
<h2>Limits</h2>
<ul><li>We have rebuilt the rules of the other programs in Python, from their manuals. We have not run Excel, SPSS, Stata, R or Julia here.</li><li>Programs differ in version and settings. New versions of Excel ask before they convert some things.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Calculate the quarters of ten numbers in every program that you can get hold of, a pocket calculator included.</li><li>Look for a function that you use often. What does it do with missing values? Read it up.</li><li>Take a finished analysis and write one page for somebody who uses another program. What does he have to know?</li></ol>''',
papers=["hyndman1996","ziemann2016","mccullough1999"],film=F("The second of September"),quiz="")

L["e3"]=dict(
lead="A company knows a thousand things. Where do they belong, so that somebody can find an answer tomorrow to a question that nobody has asked yet?",
data=["diamonds.csv"],
understand=r'''
<h2>Kitchen, pantry and cellar</h2>
<p>In the kitchen everything is within reach. One takes out an egg, puts back the milk, and it has to be <b>quick</b>. That is the database behind a shop: many small movements, each one about one thing.</p>
<p>But once a year somebody asks: how much milk did we use, by month, and has it become more? For this nobody wants to search through the kitchen, and nobody should stand in the cook’s way. So one builds a <b>warehouse</b>: tidy shelves, everything labelled, made for large questions.</p>
<p>Then there is the cellar. Photos, sound recordings, logs, everything goes in as it comes. Perhaps somebody will need it. This is called a <b>data lake</b>. It is cheap and takes everything. But a cellar without a list soon becomes a place where nobody finds anything.</p>
<p>The <b>lakehouse</b> is the attempt to have both: cheap files as in the cellar, and beside them a <b>book</b> in which it is written which of them count at the moment.</p>
<h2>Along or across?</h2>
<p>There is a second question that sounds small and decides everything: in which order do the numbers lie? Imagine a telephone book. If you look for one person, it is good that name, street and number stand side by side. If you want to know how many streets there are, you have to turn every page.</p>
[[sim:shelf]]
<h2>Three things people get wrong</h2>
[[mis:First collect everything, then see.||Without a label, nobody knows in two years what column 17 means.
One database for everything is simplest.||Until the yearly report brings the shop to a halt.
Storing data is free.||The disk is cheap. Knowing what is on it is not.]]''',
master=r'''
<h2>A star</h2>
<p>In the middle of a warehouse stands a long table with what <b>has happened</b>: who, where, when, how much. Around it stand short tables that say what the numbers mean. Drawn on paper, it looks like a star.</p>
[[code:e3_1||Around the sales]]
<p>The first question was planned. The second one, whether Saturday is stronger, was not. And yet it is a single line, because the weekday stands in the table of days. (It is not stronger. Our shop is invented, and all days are equal.)</p>
<p>The last line shows why names do not stand beside each sale: 393,252 letters instead of 107. But the more important reason is another one. If a town changes its name, there is <b>one</b> place to correct.</p>
<h2>Rows or columns</h2>
[[code:e3_2||What has to be read]]
[[eq:\text{read}_{\text{rows}}=n\cdot\sum_{j}b_j\qquad\text{read}_{\text{columns}}=n\cdot\sum_{j\in\text{question}}b_j||Whoever stores in rows reads all columns of all rows. Whoever stores in columns reads only those that occur in the question. n is the number of rows, b the bytes of a column.]]
<p>Twenty thousand diamonds with ten columns. The question needs two of them. In rows 955,263 bytes have to be read, in columns 245,651. And packed, only <b>51,144</b>. That is nearly 19 times less.</p>
<p>Why do columns pack so well? Because similar things lie side by side. In the column “cut” there are only five words. In the order of the file, there are 13,095 changes from one word to another. After sorting there are <b>five entries</b>: so many times Fair, so many times Good, and so on. The column shrinks from 7,534 bytes to 46.</p>
<p>But one can sort only once. The file was sorted by price. Now the price is no longer in order, and its column grows from 43,610 to 57,517. So one sorts by what is asked for most often.</p>
<p>The price for this stands in the middle: whoever wants a single diamond with everything about it has to go to ten places in place of one. So the shop itself stays with rows.</p>
<h2>What you must believe</h2>
<ul><li><b>The questions mostly need few columns and many rows.</b> For the opposite, rows are better.</li><li><b>One row stands for one thing.</b> If a sale with three products is sometimes one row and sometimes three, every sum is wrong.</li></ul>
<h2>Exercises</h2>
[[ex:100 columns of the same width, a question needs 4. What share has to be read in column storage?||4%.]]
[[ex:A column has a million rows, sorted, with 12 different months. How many entries “so many times the same” are there?||12.]]
[[ex:50,000 sales, each one with the name of the town, 8 letters on average. How many letters does one save with a table of 10 towns?||About 400,000 − 80 = 399,920.]]''',
discover=r'''
<h2>The question</h2>
<p>A lake is a folder full of files. Ada deletes ten wrong rows from the file a. In the same minute Ben adds five to it. What is in the folder afterwards?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Files are never changed.</b> Whoever changes something writes a new one.</li><li><b>A book</b> says which files count. Each change is one new line in it.</li><li><b>Without a check:</b> everybody simply writes his line. <b>With a check:</b> if somebody else has replaced my file in the meantime, I have to begin again.</li><li><b>Guess</b> how many rows come out without a check. 295 would be right.</li></ol>
[[code:e3_3||The book beside the lake]]
<h2>Read the result carefully</h2>
<p>Without a check there are <b>395</b> rows at the end. Both new versions of the file stand in the book, side by side, and nearly all rows count twice. No program has complained. With a check, Ben’s first attempt is turned down. He looks again, puts his five rows on top of Ada’s version, and it is right.</p>
<p>And one gets two things for free. One can <b>go back</b>: state 0 is still there, as long as nobody clears up. And work that breaks off is never visible. The ten files may lie there half finished, but as long as they are not in the book, they do not exist for anybody.</p>
<p>In 2020 this idea was described for very large lakes under the name Delta Lake. It is far older. A bookkeeper has never erased anything either. He wrote a new line.</p>
<h2>Try to break it</h2>
<ul><li>Let Ben add his rows as an extra file in place of replacing a. Does he still have to begin again?</li><li>Sort the diamonds by clarity first. Which columns become smaller, which larger?</li><li>Add a second fact table to the shop: returns. Which of the small tables can both share?</li></ul>
<h2>Limits</h2>
<ul><li>We measure bytes, not seconds. In a real store the way to the disk and the network count as well.</li><li>Our program that breaks off is only a counter. That nothing is visible with a book follows from the rule, we have not discovered it.</li><li>Twenty thousand rows are few. In the lesson about a thousand machines you can see what happens with more.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Look at a table that you use. What does one row stand for? Say it in one sentence. Is it true for all rows?</li><li>Take a till receipt and draw the star around it.</li><li>Find a folder with files like “final”, “final2”, “really_final”. What would have to stand in a book beside it?</li></ol>''',
papers=["abadi2008","melnik2010","armbrust2020"],film=F("Along or across"),quiz="")

L["e8"]=dict(
lead="It works on your machine. On mine it stops. So how do you send the machine along?",
data=[],
understand=r'''
<h2>Grandmother’s recipe</h2>
<p>You have the recipe for your grandmother’s cake, word for word. It turns out differently. Her oven runs hotter, her flour is finer, and “a cup” was <b>her</b> cup. The recipe was complete. The kitchen was missing.</p>
<p>A program is a recipe, too. It needs other programs, in certain versions, and these need others again. All of this goes on changing. So it runs today with you, and tomorrow no longer with me.</p>
<h2>Send the kitchen</h2>
<p>In the 1950s ships were loaded by hand, sack by sack. Then somebody had the idea of putting everything into <b>boxes of the same size</b>. Since then the crane does not care whether there are shoes or bananas inside. With programs one does the same today. A <b>container</b> holds the program and everything around it. Whoever can open the box can run what is inside. The best-known tool for this is called Docker.</p>
<p>If there are hundreds of boxes, somebody has to look after them: is one missing, is one too full, has one fallen over? A program such as Kubernetes does this. One does not tell it <b>what to do</b>, but <b>how it should be</b>: “four of them are to run”. It looks, compares, and puts it right, again and again, like a thermostat.</p>
<h2>The queue at the counter</h2>
<p>How many counters does a post office need? If one clerk can serve ten people an hour, and nine come, one would be enough. But the nine do not come evenly.</p>
[[sim:queue]]
<h2>Three things people get wrong</h2>
[[mis:The cloud is somewhere in the air.||It is somebody else’s computer. One rents it by the hour, and it stands in a hall and needs electricity.
A server that is 95% busy is used well.||The people in front of it wait about twenty times as long as they are served.
In a container everything is safe.||It holds what was put into it, including old mistakes. Somebody has to renew it.]]''',
master=r'''
<h2>Which version?</h2>
[[code:e8_1||The same program, four days]]
<p>Four times the same program is installed, and each time it gets the same four values, one of which is missing. With Ada and Ben it stops. With Cem the result is 6.00. On the server it is <b>4.50</b>. Nobody has changed a line. Only the box “numbers” has got a new version, and there a gap counts as zero.</p>
<p>The error message is the harmless case. The dangerous one is November: everything runs, and the number is a different one.</p>
<p>The remedy is a small file, the <b>lock file</b>. In it stands exactly what was installed. Whoever installs with it gets the same, even in two years.</p>
<h2>Layers</h2>
[[code:e8_2||What changes often comes last]]
[[eq:\text{name}_k=h(\text{name}_{k-1}\,\|\,\text{content}_k)||Each layer gets its name from the name of the layer below and from what it brings itself. If one thing changes, all names above it change, and everything there is built again.]]
<p>An image is built in layers, like a cake. What has not changed is not baked again. So the <b>order</b> decides. If the program, which changes twenty times a day, stands at the top, a change costs 3 seconds. If it stands at the bottom, it costs 243. Over the day this makes <b>5 minutes or 85</b>, and 25 gigabytes are sent around for nothing.</p>
<h2>How many servers?</h2>
[[eq:\text{wait}=\frac{\rho}{1-\rho}\cdot\text{work}||For one server, if requests come by chance and need different amounts of time. ρ is the share of time in which it is busy. Near 1 the denominator goes to zero.]]
<p>If a server is half busy, one waits on average as long as one is served. At 90% it is nine times as long, at 95% nineteen times. That is the whole secret of every queue: it does not grow evenly, it <b>tips over</b>. In the last part we let real requests come and check it.</p>
<h2>What you must believe</h2>
<ul><li><b>A request may land on any server.</b> So nothing important may be remembered only there.</li><li><b>A box can be thrown away at any time.</b> Whatever has to stay is stored outside.</li></ul>
<h2>Exercises</h2>
[[ex:A server is 75% busy, a request needs 200 ms. How long does one wait on average?||0.75/0.25 · 200 = 600 ms.]]
[[ex:300 requests a second, 50 ms each. How many servers are needed at least, and how many at 60%?||300 · 0.05 = 15. At 60%: 25.]]
[[ex:Layers: system, packages, data, program. The data change. What is built again?||The data and the program.]]''',
discover=r'''
<h2>The question</h2>
<p>A request needs a tenth of a second. How busy may a server be before people begin to wait? And who calls more servers when the crowd comes at noon?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>40,000 requests</b> that come by chance, at five different loads.</li><li><b>One server,</b> or four servers behind one queue, equally busy.</li><li><b>A thermostat:</b> every minute it looks how busy the servers are, and orders so many that it would be 60%. In minute 5 we let six of them fail.</li><li><b>Guess</b> how long one waits at 90%.</li></ol>
[[code:e8_3||Waiting, and a thermostat]]
<h2>Read the result carefully</h2>
<p>If the server is half busy, one waits 99 milliseconds. At 90% it is <b>937</b>, and one in twenty waits longer than three seconds. Four servers behind <b>one</b> queue do much better: at 90% only 194 milliseconds. So do not open four tills with four queues. Open four tills with one.</p>
<p>At 95% the formula says 1,900 milliseconds, and we have found 1,528. Close to the edge, chance decides for a long time, and even 40,000 requests are few.</p>
<p>Below, the thermostat is at work. In minute 3 the crowd comes, and for two minutes it is too late: it can only answer to what it has <b>seen</b>. In minute 5 six servers fail. Nobody calls anybody. A minute later there are twenty again. What one knows beforehand, one should not let a thermostat find out. That is why shops open more tills before Christmas, and not when the queue has reached the street.</p>
<h2>An agreement in place of a visit</h2>
<p>If a program is to be used by others, it needs a counter with fixed rules: which questions may one ask, what does one get back, what happens in case of an error? This is called an <b>interface</b>, or API. Behind it one may rebuild everything. In front of it nothing may change without notice, because one does not know all those who rely on it.</p>
<p>One rule is worth more than all others: the same request, sent twice, should have <b>the same effect as once</b>. Networks lose answers. Then the sender does not know whether the order has arrived, and sends it again. If he gets two parcels, the counter was badly built.</p>
<h2>Try to break it</h2>
<ul><li>Give each request exactly 0.1 seconds in place of a random time. How much shorter does the wait become?</li><li>Let ten percent of the requests take ten times as long. Who suffers from it?</li><li>In the first program, let the server install without a lock file every month. In which month does the result change?</li></ul>
<h2>Limits</h2>
<ul><li>The boxes “plot” and “numbers” are invented. That a new version treats gaps differently does happen in reality.</li><li>We have simulated containers, not started any. The seconds and megabytes are typical sizes, not measurements.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a program that you wrote a year ago. Does it still run? What has changed around it?</li><li>Count for ten minutes at a till: how many come, how long does one need, how many wait? Compare with the formula.</li><li>Write down everything that a stranger would need to repeat your last calculation on an empty computer.</li></ol>''',
papers=["boettiger2015","burns2016","kurtzer2017"],film=F("Send the kitchen"),quiz="")

L["p4"]=dict(
lead="A law comes into force, and something changes. Was it the law?",
data=["donation.csv"],
understand=r'''
<h2>The rooster and the sun</h2>
<p>Every morning the rooster crows, and then the sun rises. Nobody believes that he has done it. But if a minister makes a law and then unemployment falls, he says: that was me. Perhaps it was. Perhaps it would have fallen anyway.</p>
<p>In economics one can rarely repeat something in a laboratory. A country cannot be drawn by lot. So one looks for <b>somebody to whom it did not happen</b> and who is otherwise similar. The question is always the same: what would have been without it?</p>
<h2>Yes, no, or nothing</h2>
<p>In the United States one is asked when getting a driving licence whether one wants to donate organs after death. For a long time one could leave the box empty. In the summer of 2011 California changed this: now everybody had to say <b>yes or no</b>. Many experts expected that more people would say yes. Whoever is asked directly will hardly say no to something so good. We look at what happened.</p>
<h2>The man with the ten letters</h2>
<p>You get a letter: “The price of this share will rise tomorrow.” It does. The next day another one, right again. Ten days in a row. Then he asks for money. Would you give it to him?</p>
<p>He had begun with 10,240 letters. To half of them he wrote “it will rise”, to the others “it will fall”. Afterwards he only wrote to those who had got the right letter. After ten days there are ten people left who believe that he is a genius.</p>
[[sim:market]]
<h2>Three things people get wrong</h2>
[[mis:After the law it fell, so the law has worked.||Compare with places without the law. Perhaps it fell there, too.
An economist can say what the share will do.||What everybody knows is already in the price. Whoever knows more will hardly write it in a newspaper.
The model fits the last ten years perfectly.||Then it was perhaps chosen because of that. Ask how many others were tried.]]''',
master=r'''
<h2>California and the others</h2>
[[code:p4_1||Before and after, here and there]]
[[eq:\hat\delta=(\bar y_{\text{CA,after}}-\bar y_{\text{CA,before}})-(\bar y_{\text{rest,after}}-\bar y_{\text{rest,before}})||How much California has changed, minus how much the others have changed in the same time. What happened everywhere falls out.]]
<p>In California the share fell by 0.85 points. In 26 other states it rose by 1.39 in the same time. So the difference is <b>−2.25 points</b>. The new question has not helped, and it has perhaps done harm. Judd Kessler and Alvin Roth, who collected these data, then asked people in an experiment, and there, too, the forced choice did not bring more donors.</p>
<p>The last line guards against a typical mistake. California lies nearly 20 points below the others. But that was already so before. A difference in <b>level</b> says nothing about the law.</p>
<h2>What this rests on</h2>
<ul><li><b>Without the law, California would have moved like the others.</b> One cannot see this. One can only look whether they moved together before.</li><li><b>Nothing else happened in California at the same time.</b></li><li><b>The others were not affected.</b></li></ul>
<h2>Is that a lot?</h2>
[[code:p4_2||Twenty-six laws that never were]]
<p>Now the honest test. We act as if each other state had made such a law, although none has. If such “effects” come out there, too, then −2.25 is nothing special. And indeed, California is only <b>third from below</b>, and 5 of 27 states lie at least as far from zero. In New Hampshire it is −4.7, and in Michigan +12.5, without any such law.</p>
<p>So with this method, chance produces something of this size in about <b>one of five</b> cases. The authors calculate differently, use the variation inside the states, and are more certain. Both can be read together: the hoped-for increase has <b>not</b> come. Whether it did harm, these six quarters alone do not show beyond doubt.</p>
<h2>Exercises</h2>
[[ex:Region A rises from 50 to 58, region B without the law from 40 to 45. What is the difference of the differences?||8 − 5 = 3.]]
[[ex:In 1 of 20 places without a law the “effect” is at least as large as in yours. What is the share, if one counts your own as well?||2 of 21, about 10%.]]
[[ex:Twenty worthless ideas, each looks good by chance in 5% of cases. How likely is it that at least one looks good?||1 − 0.95²⁰ = 64%.]]''',
discover=r'''
<h2>The question</h2>
<p>A thousand people each have a rule for buying and selling. We know, because we have made the world, that <b>none of them is worth anything</b>: each one throws a coin every morning. How good does the best one look?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The market</b> goes up or down by about one percent a day, on average by nothing.</li><li><b>One year as past, one as future.</b> The best of the past is chosen.</li><li><b>Choose from</b> 1, 10, 100 and 1,000 rules.</li><li><b>Guess</b> what the best of a thousand has won.</li></ol>
[[code:p4_3||The best of a thousand]]
<h2>Read the result carefully</h2>
<p>The best of a thousand coin throwers has won <b>63%</b> in a year, with a t value of 3.2. In a paper one would write: highly significant. In the second year it wins 11%, and that is luck again: another world would have given a loss. The best ones of ten lose 2% on average.</p>
<p>Look at the first column. The more rules one tries, the better the best one looks, although nothing has become better. David Bailey and his colleagues have shown this in 2014 for the finance industry, and called it by a hard name in their title. So the question for every wonderful curve is: <b>how many others were there?</b></p>
<p>And even if a rule had been good: it changed its mind 116 times. At a tenth of a percent each time, 63% becomes 45%.</p>
<h2>And in a company?</h2>
<p>The same happens every day without any stock exchange. Twenty versions of a website are tried, and the best one is celebrated. Forty branches are compared, and the manager of the best one is promoted. Before one learns from the winner, one should ask what the best one would look like if all were equal.</p>
<h2>Try to break it</h2>
<ul><li>Leave out Michigan and New Hampshire in the second program. Where does California stand now? And may one do that?</li><li>Give one of the thousand rules a real advantage, 53% right days. How often is it the best one?</li><li>Let all rules pay the cost of a tenth of a percent. How many still win?</li></ul>
<h2>Limits</h2>
<ul><li>Six quarters and one state. That is little for a large question.</li><li>The other states were chosen by the authors as fitting for a comparison.</li><li>Real prices have quiet and wild times. Ours do not.</li><li>This is a lesson about evidence. It is no advice on what to do with your money.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take a law from your country and a number that should change because of it. To whom did it not happen?</li><li>Ask ten people to predict ten coin throws. How many does the best one get right? Then let him go on.</li><li>Look for an advertisement with a return in the past. What is written there in small letters?</li></ol>''',
papers=["kessler2014","bertrand2004b","bailey2014"],film=F("Yes, no, or nothing"),quiz="")

L["t6"]=dict(
lead="You have found something. Now others will have to live with it. What do you owe them?",
data=["bcg.csv"],
understand=r'''
<h2>Twice the risk</h2>
<p>In October 1995 a warning went out in Great Britain: a new contraceptive pill doubles the risk of dangerous blood clots. That was true. Many women stopped taking the pill, in fear. In the following year there were many more unwanted pregnancies and abortions.</p>
<p>The warning had left out one sentence. The risk had risen from about <b>1 in 7,000 to 2 in 7,000</b>. Both sentences are true. Only with one of them can a person decide.</p>
<p>So explaining is not the decoration at the end of research. It is the place where a finding meets people. And whoever explains chooses: which number, which word, which comparison.</p>
<h2>Who may speak?</h2>
<p>A group sits around a table. The most important person says what she thinks. Then the others are asked. What will they say? Mostly the same. The group then looks <b>united</b>, and the boss feels confirmed. But she has not learned anything. She has only heard an echo.</p>
[[sim:meeting]]
<p>To lead does not mean to have the best idea. It means to make sure that the best idea <b>is said</b>, also by the youngest person in the room, and also if it is unpleasant.</p>
<h2>Whose river is it?</h2>
<p>A dam brings electricity for a whole city. A hundred families lose their valley. On average it is a gain. But nobody lives on average.</p>
<h2>Three things people get wrong</h2>
[[mis:If one explains it simply, it is no longer correct.||It is no longer complete. Whether it is correct depends on what one leaves out.
I only find out facts. What others do with them is not my business.||Whoever can foresee it is already part of it.
We were all of one opinion, so it must be right.||Perhaps only the first one had an opinion.]]''',
master=r'''
<h2>Four true sentences</h2>
[[code:t6_1||The same finding, four times]]
<p>A large British trial of the vaccine against tuberculosis. “76% fewer cases” is true. “1.47 points fewer” is true. “4.6 instead of 19.3 of a thousand” is true. And “68 people have to be vaccinated so that one is spared” is true, too.</p>
<p>Now the invented remedy: <b>“half as many cases”</b>. That sounds nearly as good. But it means 0.2 instead of 0.4 of a thousand, and one has to treat 5,000 people to spare one. The first sentence hides this. The third one shows it.</p>
[[eq:1-\frac{p_1}{p_0}\quad\text{hides}\quad p_0,\qquad p_0-p_1\quad\text{shows it}||The share by which something falls says nothing about how large it was before. So one always gives the starting value as well, best as people out of a thousand.]]
<p>Below there are two versions of the same result. Version A has 24 words in its sentence, and every second word is long. Version B has 6 words in a sentence, and no long ones. It is not less exact. It even says more: that there was a lot.</p>
<h2>Nine people decide</h2>
[[code:t6_2||How should they talk?]]
<p>Each of them is right in 65% of cases. If all <b>write it down first</b> and then the majority counts, the group is right in 83%. If one speaks after the other and people join in, it is 77%, and in more than half of the meetings all are of one opinion in the end.</p>
<p>If the boss speaks first and 70% follow her, it is <b>65.0%</b>. That is exactly as much as one person alone. Eight people have come for nothing.</p>
<p>So the rule for every meeting is simple and costs two minutes: first everybody writes, then one talks, and whoever has the most power speaks last.</p>
<h2>What you must believe</h2>
<ul><li><b>People make different mistakes.</b> If all have read the same wrong newspaper, the majority does not help either.</li><li><b>Each one is right more often than wrong.</b> Below 50%, a large group makes it worse.</li></ul>
<h2>Exercises</h2>
[[ex:A risk rises from 1 in 7,000 to 2 in 7,000. By how many percent, and by how many of a million people?||100%, and about 143 of a million.]]
[[ex:Of a thousand people, 30 instead of 50 fall ill. How many have to be treated so that one is spared?||1/0.02 = 50.]]
[[ex:Three people, each one right in 80% of cases. How often is the majority right?||0.8³ + 3 · 0.8² · 0.2 = 89.6%.]]''',
discover=r'''
<h2>The question</h2>
<p>Four plans for a river, a thousand people. Which one is the best? We calculate it in five ways, and all five are honest.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>For each plan</b> we know what it brings to each person in a year.</li><li><b>Five views:</b> the mean, the person who is worst off, how many lose something, the person in the middle, and the mean if losses count twice.</li><li><b>Guess:</b> does the same plan win every time?</li><li><b>And then:</b> what if the dam could break?</li></ol>
[[code:t6_3||Whose river?]]
<h2>Read the result carefully</h2>
<p>On average the dam wins, with 120 euros. The person in the middle prefers it, too. But a hundred people lose 1,500 euros each, every year. Whoever looks at the worst off, or at how many lose, comes to another plan: build the dam, and <b>pay the hundred</b> properly. It costs the others a little, and nobody is worse off than before.</p>
<p>No calculation says which view is the right one. That is no longer mathematics. But the calculation can show <b>that one has to choose</b>, and who pays for which choice. Whoever only prints the mean has already chosen, and does not say so.</p>
<p>The last table is about what one does not know. If the dam breaks with a chance of 5%, there are 20 euros left of the gain on average. But the average hides again who stands below the dam.</p>
<h2>Four questions before you begin</h2>
<p>Jack Stilgoe and his colleagues have written down in 2013 what responsible research means. In plain words:</p>
<ol><li><b>Look ahead.</b> What could happen with it, also what nobody wants?</li><li><b>Look at yourself.</b> What do I take for granted? Who pays me?</li><li><b>Ask the others.</b> Before it is decided, and not afterwards.</li><li><b>Be ready to change it.</b> Or to stop.</li></ol>
<h2>Try to break it</h2>
<ul><li>How much would the hundred have to get so that the dam with payment also wins for the mean?</li><li>In the meeting, let two of the nine know the matter very well, with 90%. Should they speak first?</li><li>Rewrite the summary of a paper so that your grandmother can retell it. What did you have to leave out?</li></ul>
<h2>Limits</h2>
<ul><li>The river, the euros and the people are invented. A valley can hardly be paid for in euros anyway.</li><li>Our measure for hard sentences only counts words. A short sentence can be nonsense.</li><li>The figures about the pill are those that Gerd Gigerenzer and others report. That more pregnancies followed is well documented. How many of them came from the warning can only be estimated.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a headline with “twice the risk” or “half the risk”. Look for the starting value. Write the headline anew.</li><li>In your next meeting, let everybody write first. Compare with what is said otherwise.</li><li>Take your own project. Name one person who has to live with the result and was not asked. Ask.</li></ol>''',
papers=["gigerenzer2007","lorenz2011","stilgoe2013"],film=F("What do you owe them?"),quiz="")
