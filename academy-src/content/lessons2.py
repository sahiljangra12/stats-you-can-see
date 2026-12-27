"""More lessons. Same form as lessons.py: formulas between $ signs, [[...]] blocks filled in by build.py."""
L={}
L["s11"]=dict(
lead="Some patients are still well when the study ends. Some move away. You know only that their story lasted at least so long. Throw them out and you lie, call them finished and you lie as well. There is a third way, and it needs nothing but multiplication.",
data=["remission.csv"],
understand=r'''
<h2>How long do light bulbs last?</h2>
<p>You buy ten light bulbs and switch them on in January. In December you write a report. Six have failed, after 2, 3, 5, 6, 8 and 9 months. Four are still shining. How long does a bulb last?</p>
<p>Take the average of the six that failed and you get 5.5 months. But those six are the <b>bad</b> ones. You left out the best four because they were good. Or call the four finished today, and take the average of all ten. Better, and still too low, because they will go on.</p>
<p>An unfinished story is not a missing one. A bulb that has shone for 12 months tells you a lot: it survived month 1, month 2, and every month until 12. It only says nothing about month 13.</p>
<h2>Ask month by month</h2>
<p>So change the question. Not “how long does it last?” but “of those still shining at the start of this month, what share gets through it?” Every bulb can answer that for as long as you watch it. Then multiply the shares. That is the whole idea of the <b>Kaplan–Meier curve</b>.</p>
[[sim:survival]]
<h2>Where unfinished stories hide</h2>
<ul><li><b>Medicine.</b> Patients who are alive when the study closes.</li><li><b>Companies.</b> Customers who have not left yet. Their average stay cannot be read off from those who left.</li><li><b>Projects.</b> “Our finished projects took four months” leaves out the ones that never end.</li></ul>
<h2>Three things people get wrong</h2>
[[mis:Unfinished cases are useless, so remove them.||They are often the best ones. Removing them makes everything look shorter.
The curve ends at 45%, so 45% are cured.||The curve only ends because nobody was watched for longer.
Every gap can be handled like this.||Only if stopping has nothing to do with what would have come next. If patients leave because they feel worse, the curve is too high.]]''',
master=r'''
<h2>Multiply the shares</h2>
<p>Let $t_1\lt t_2\lt\dots$ be the times at which something happened. At time $t_i$ there were $n_i$ people still being watched, and $d_i$ of them had the event.</p>
[[eq:\hat S(t)=\prod_{t_i\le t}\Big(1-\frac{d_i}{n_i}\Big)||The chance to get past time t is the product of the chances to get past every event before it.]]
[[sym:\hat S(t)||the estimated share that has not had the event by time t
n_i||people at risk: still watched, and nothing has happened to them so far
d_i||events at exactly this time]]
<p>Unfinished people count in $n_i$ as long as they are watched. Afterwards they silently leave. They never make the curve drop, but they make later drops larger, because fewer people carry them.</p>
<h2>The bulbs by hand</h2>
<p>Ten bulbs, failures after 2, 3, 5, 6, 8 and 9 months, four still shining after 12. Nobody leaves early, so the product is simply $\tfrac{9}{10}\cdot\tfrac{8}{9}\cdot\tfrac{7}{8}\cdots$, and after nine months it is $\tfrac{4}{10}$. The curve passes one half at month 8. So half of the bulbs last about 8 months or longer. The average of the failed ones said 5.5.</p>
<p>Now let one bulb be stolen after 4 months. At month 5 only seven are at risk instead of eight: two failed and one is gone. The curve goes from $0.8$ to $0.8\cdot\tfrac{6}{7}=0.686$ instead of $0.7$.</p>
[[code:s11_1||Two curves from a real trial, from scratch]]
<h2>Why it is right</h2>
<p>To survive until time $t$ you must survive every step before it. By the rule for conditional probabilities</p>
[[eq:P(T>t)=\prod_{t_i\le t}P\big(T>t_i\mid T\ge t_i\big)||A long life is a chain of short ones.]]
<p>Each factor needs only the people who are there at that moment. If those who are still watched resemble those who left, the share $1-d_i/n_i$ estimates it fairly. That assumption is called <b>independent censoring</b>, and the data cannot check it.</p>
<h2>One number for the speed</h2>
<p>If the risk is the same in every week, the rate is the number of events divided by <b>all</b> the time anybody was watched:</p>
[[eq:\hat\lambda=\frac{\sum_i d_i}{\sum_j t_j}||Events, divided by the total time under observation of everybody, finished or not.]]
[[code:s11_2||The unfair averages and the fair one]]
<p>Leaving the twelve unfinished stories out gives 12.1 weeks. Counting them gives one relapse for every 39.9 weeks of watching. The careless average is wrong by more than a factor of three.</p>
<h2>What you must believe</h2>
<ul><li><b>Leaving is not a message.</b> Those who drop out would have gone on like the others.</li><li><b>The clock starts at the same event for everybody.</b> Here: the start of the remission.</li><li><b>Enough people at the end.</b> The last steps rest on a handful, and look as solid as the first.</li></ul>
<h2>Exercises</h2>
[[ex:Five people are watched. Events after 1, 3 and 4 years. One leaves after 2 years, one is still well after 5. Calculate the curve.||After 1 year: 4/5 = 0.8. After 3 years three people are at risk, so 0.8 · 2/3 = 0.533. After 4 years two are at risk, so 0.533 · 1/2 = 0.267.]]
[[ex:A shop writes: “Our customers stay for 14 months on average.” The number comes from customers who have left. What is wrong?||The loyal ones are missing. The figure describes those who left, and it will be lowest for a young shop, where nobody could have left after five years.]]
[[ex:In a trial, patients who feel worse stop coming. In which direction is the curve wrong?||Too high. The people at greatest risk disappear without an event being written down, and those who remain are healthier than those who left.]]''',
discover=r'''
<h2>The question</h2>
<p>Around 1960, doctors asked whether the drug 6-mercaptopurine keeps leukaemia away for longer once it has gone back. The file holds 42 patients in 21 pairs. In each pair one received the drug and one a placebo. It gives the weeks until the illness returned, or until the last time the patient was seen well.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Who is unfinished?</b> Twelve patients with the drug, and nobody with the placebo. Any method that drops them punishes the drug for working.</li><li><b>Which comparison?</b> The whole curves, not the averages.</li><li><b>What could go wrong?</b> If stopping depended on health, the curves would be too good.</li></ol>
[[code:s11_3||Are the two curves different?]]
<h2>Read the result carefully</h2>
<p>If the drug did nothing, we would expect 19.3 relapses in its group. There were 9. A gap this large would appear by luck about 4 times in 100,000. Without the drug, relapses came 4.6 times as fast. Half of the placebo patients had relapsed after 8 weeks. With the drug that took 23 weeks.</p>
<p>What the result does <b>not</b> say: that anybody was cured. With the drug, no patient was watched for longer than 35 weeks.</p>
<h2>Try to break it</h2>
<ul><li>Suppose all twelve unfinished patients had relapsed the day after they were last seen. Change <code>ended</code> to 1 for all of them and run the code again. That is the worst case. Does the drug still look better?</li><li>The test above ignores that the patients came in pairs. What would you change?</li></ul>
<h2>Limits</h2>
<ul><li>42 patients are few, and only six of the drug group are still being watched at week 23.</li><li>Relapse is not death. A treatment can delay the one and not the other.</li><li>The file does not say why a patient was no longer seen.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a number in the news that is an average time: a stay, a wait, a life. Who is unfinished, and were they counted?</li><li>How long do your own unfinished projects live? Collect start dates and draw the curve. Decide first what counts as an event.</li><li>Read the paper on multiple imputation below. Which gaps in your data could it fill, and which not?</li></ol>''',
papers=["kaplan1958","gehan1965","freireich1963","sterne2009"],
film=("At least twelve months","6 to 7 minutes",[
("0:00","A dark room. Ten light bulbs hang in a row. One goes out. Then another.","How long does a light bulb last? Watch, and you will know. If you can wait."),
("0:50","December. Six are dark, four still shine. A hand writes the lifetimes of the dark ones into a table and leaves out the others.","The report is ready. It is about the wrong six."),
("1:50","The four shining bulbs move into the table. Beside each stands a number with an open end.","At least twelve months. That is not nothing."),
("2:50","The row of months becomes a staircase. At each step the shares are counted, and the staircase goes down a little.","Do not ask how long. Ask who gets through this month."),
("4:00","A hospital corridor around 1960. Two lists of 21 names without faces. One list has open ends.","The best news in this study was in the column nobody knew how to add up."),
("5:20","Two staircases, one steep, one flat.","Nine, where chance would have given nineteen."),
("6:10","The dark room again. Four bulbs.","What has not ended yet also has something to say."),
]),quiz="")

L["c3"]=dict(
lead="A database does not want to know how you would search. It wants to know what the answer should look like. A few words are enough: which rows, grouped by what, and what to do with each group. One of these words, JOIN, has quietly doubled the sales of many companies.",
data=["gapminder.csv"],
understand=r'''
<h2>The month with double sales</h2>
<p>A small shop sold three things in May, for €100 each. Its boss wants a list with the payments beside the orders. The next morning the report says €400. Nobody bought anything more.</p>
[[table:Invented numbers. Maya paid her order in two parts||Order|Customer|Amount|Payments||1|Maya|€100|two of €50||2|Omar|€100|one of €100||3|Lin|€100|one of €100]]
<p>The list has one line for each <b>pair</b> of order and payment that belong together. Maya’s order pairs up twice, so it stands there twice, and so does its €100. Add up the column and you get €400. Nothing went wrong in the computer. It did exactly what it was asked.</p>
<h2>Say what, not how</h2>
<p>In SQL you describe the answer. This is a complete question to a table with the life expectancy of 142 countries:</p>
<pre class="sq"><code>SELECT continent, AVG(life_expectancy)   -- what I want to see
FROM life                                -- from which table
WHERE year = 2007                        -- only these rows
GROUP BY continent                       -- one line for each of these</code></pre>
<p>Whether the table has a thousand rows or a hundred million, the question stays the same. How to find the answer is the business of the machine.</p>
<h2>Joining is pairing</h2>
<p>Two tables are joined by a <b>key</b>, here the customer. Every row on the left meets every row on the right with the same key. One and one make one line. Two and two make four.</p>
[[sim:join]]
<h2>Three things people get wrong</h2>
[[mis:A join looks things up, so the number of rows stays the same.||Only if the key appears at most once on the other side. Otherwise rows multiply. With INNER JOIN they can also vanish.
The right number of rows means that the join was right.||One customer can vanish while another is doubled. Compare a sum that you know, not only the count.
AVG over countries is the average of the people.||It gives Iceland and China the same weight. Ask yourself what one row is before you take an average.]]''',
master=r'''
<h2>The order in which a query thinks</h2>
<p>You write SELECT first, but it is carried out almost last: FROM and JOIN, then WHERE, then GROUP BY, then HAVING, then SELECT, then ORDER BY, then LIMIT. That explains two errors everybody meets. WHERE cannot see an average, because the groups do not exist yet. That is what HAVING is for.</p>
[[code:c3_1||One question, from beginning to end]]
<h2>How many rows does a join have?</h2>
<p>Let the key $k$ appear $a_k$ times on the left and $b_k$ times on the right.</p>
[[eq:\text{rows}_{\text{inner}}=\sum_k a_k\,b_k||For each key, multiply how often it appears on both sides. Then add up.]]
[[eq:\text{rows}_{\text{left}}=\sum_k a_k\,\max(b_k,1)||The same, but rows on the left without a partner stay, with empty cells.]]
<p>For the shop: $1\cdot2+1\cdot1+1\cdot1=4$. A total of a column on the left stays right only if every $b_k$ is 1. That is a rule you can check <b>before</b> you join: count the rows and count the different keys on the right. If the two numbers differ, stop and think.</p>
<h2>What one row is, decides what the average means</h2>
<p>The mean of the countries and the mean of the people are two different questions. For the second one, weight each country by its population $w_i$:</p>
[[eq:\bar x_w=\frac{\sum_i w_i\,x_i}{\sum_i w_i}||Add up the years of all people, divide by the number of people.]]
[[code:c3_2||Two averages, and a join that invents a billion people]]
<p>In Asia the two averages differ by more than a year. In the last part, the second table had two notes for India. After the join India stands there twice, and 1.24 billion people have become 2.35 billion.</p>
<h2>Long and wide</h2>
<p>Data for people to read are often wide: one row for each country, one column for each year. Data for machines are better long: one row for each country <b>and</b> year. A table is tidy if each variable is a column, each observation is a row and each kind of thing has its own table. Then every question is again WHERE and GROUP BY, and a new year is a new row instead of a new column.</p>
<h2>Nothing is not zero</h2>
<p>An empty cell is NULL, which means “unknown”. A comparison with something unknown is itself unknown, and WHERE keeps only what is true. So <code>WHERE country &lt;&gt; 'Japan'</code> also drops all rows without a country, and <code>COUNT(note)</code> counts fewer rows than <code>COUNT(*)</code>.</p>
<h2>Exercises</h2>
[[ex:The left table has the keys A, A, B, C. The right one has A, B, B, D. How many rows do INNER JOIN and LEFT JOIN give?||Inner: A gives 2 · 1, B gives 1 · 2, C and D give nothing. Together 4. Left: C stays as well, so 5.]]
[[ex:How do you repair the shop’s report without giving up the payments?||Add up the payments first, so that there is one row for each order. Then join. In general: bring both sides to one row for each key before they meet.]]
[[ex:Write the query that finds all continents in which at least one country had a life expectancy below 45 years in 2007.||SELECT DISTINCT continent FROM life WHERE year = 2007 AND life_expectancy < 45. Or with GROUP BY continent HAVING MIN(life_expectancy) < 45.]]''',
discover=r'''
<h2>The question</h2>
<p>Between 1952 and 2007 people came to live longer almost everywhere. Where did they not, and when? The file has 1,704 rows: 142 countries, every five years, collected by Gapminder.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is one row?</b> A country in a year. For a change over time you need one row for each country.</li><li><b>Compare what?</b> The first and the last year hide everything in between. So also ask for every step of five years.</li><li><b>What will you count?</b> Countries, not people. Say so.</li></ol>
[[code:c3_3||From long to wide, and a question about steps]]
<h2>Read the result carefully</h2>
<p>In 140 of 142 countries life expectancy was higher in 2007 than in 1952. Two lost ground over the whole time, Zimbabwe 5.0 years and Swaziland 1.8. Compare only the two ends and the story is almost perfect.</p>
<p>The steps tell another story. In the five years before 1992, 24 countries lost ground, 23 before 1997 and 25 before 2002. That is about every sixth country. Most of them had recovered, or had gained so much earlier, that the comparison of the ends does not show it.</p>
<p>The table does not say why. The spread of AIDS in southern Africa and several wars fall into these years. That is knowledge from outside, and a hypothesis for the next table you join.</p>
<h2>Try to break it</h2>
<ul><li>How many countries fell by more than one year, not only by a little? Change the condition and run it again.</li><li>Do the falls sit on one continent? Join the result with the continent, and count the rows before and after.</li></ul>
<h2>Limits</h2>
<ul><li>Every fifth year only. A short disaster between two dates is invisible.</li><li>Many old values for poor countries are estimates.</li><li>142 countries are not all countries. Those without reliable data are missing, and they are probably not the lucky ones.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take any two tables you use. Write down what one row is in each, in a single sentence. Then predict the number of rows after the join before you run it.</li><li>Find a published average over countries, schools or shops. Calculate it again with weights. Does the message survive?</li><li>Read Codd’s paper of 1970. Which problem of the people at that time do you no longer have because of it?</li></ol>''',
papers=["codd1970","wickham2014"],
film=("Four hundred euros","5 to 6 minutes",[
("0:00","A small shop at closing time. Three receipts lie on the counter. A phone shows the report: €400.","Three things were sold today, for a hundred each. Together four hundred."),
("0:40","Two stacks of cards, orders and payments. Threads run between cards with the same name. One card has two threads.","A join does not look things up. It pairs."),
("1:40","Each thread becomes a line in a list. The card with two threads stands there twice.","The computer made no mistake. It answered another question."),
("2:40","A world map as 142 equal tiles. Then the tiles grow and shrink with the number of people.","What is one row? Most wrong averages begin where nobody asked."),
("3:50","142 lines rise over the decades. Slowly, some of them bend down.","From the first year to the last, almost all went up. On the way, not."),
("5:10","The shop again. The two payments are put together before they meet the order.","One row for each thing. Then join."),
]),quiz="")

L["d7"]=dict(
lead="Ask a computer for five groups and it will give you five. It will also do that if there are none. Finding groups is easy. Finding out whether they exist is the science.",
data=["penguins.csv"],
understand=r'''
<h2>Sorting without being told how</h2>
<p>Pour a box of buttons on a table and ask a child to make piles. It needs no instructions. It puts similar ones together. But similar in what? One child sorts by colour, another by size, and both are right.</p>
<p>A machine must be told what “similar” means: usually, a short distance between two points. A simple and very old recipe then goes like this. Put down three flags anywhere. Every button walks to the nearest flag. Every flag moves to the middle of its buttons. Repeat until nobody moves. This is <b>k-means</b>.</p>
<h2>It always finds something</h2>
<p>The recipe never says “there are no groups here”. Give it one round cloud and it cuts it like a cake. The pieces are neat, they have centres, and somebody can invent names for them.</p>
[[sim:kmeans]]
<h2>Strangers</h2>
<p>The same idea of distance finds the opposite of a group: something that lies far from everybody. A payment that does not fit the others, a machine that sounds odd, a measurement with a typing error. But “far” must respect the shape of the cloud. A person of 1.95 m is unusual, a person of 60 kg is not. A person with <b>both</b> is a stranger, although neither number is extreme.</p>
<h2>Three things people get wrong</h2>
[[mis:The algorithm found four types of customers.||It was asked for four. First show that random data would not look just as good.
The groups are in the data.||They depend on the columns you chose, on their units and on the meaning of distance. Change one and the groups change.
An outlier is a mistake, so delete it.||It is a question. It can be a typing error, or the most important row of the table.]]''',
master=r'''
<h2>What k-means minimises</h2>
[[eq:J=\sum_{j=1}^{k}\ \sum_{i\in C_j}\lVert\mathbf{x}_i-\mathbf{m}_j\rVert^2||Add up the squared distances of all points to the centre of their own group.]]
[[sym:\mathbf{x}_i||a point: one row of the table
C_j||the points of group j
\mathbf{m}_j||the centre of group j: the mean of its points
k||the number of groups. You choose it]]
<p>Both steps can only make $J$ smaller. If each point goes to the nearest centre, no distance grows. If the centre moves to the mean, the sum of the squares falls, because the mean is exactly the place where it is smallest. There are only finitely many ways to divide the points, so the process must stop. It stops in <b>a</b> valley, not always in the deepest one. That is why one starts many times and keeps the best.</p>
<h2>By hand</h2>
<p>Take the numbers 1, 2, 3, 8, 9, 10 and the poor starting centres 1 and 2. The first belongs to centre 1, all others to centre 2, whose new place is $(2+3+8+9+10)/5=6.4$. Now 1, 2 and 3 are nearer to the first one. The centres become 2 and 9, and nothing moves any more. $J=1+0+1+1+0+1=4$.</p>
<h2>How good are the groups?</h2>
<p>For each point compare the mean distance $a$ to its own group with the mean distance $b$ to the nearest other group:</p>
[[eq:s_i=\frac{b_i-a_i}{\max(a_i,b_i)}||Near 1: well inside its group. Near 0: on the border. Negative: probably in the wrong group.]]
<p>For the number 3 above: $a=(1+2)/2=1.5$ and $b=(5+6+7)/3=6$, so $s=(6-1.5)/6=0.75$. The mean over all points is the <b>silhouette</b>.</p>
[[code:d7_1||k-means from scratch, and what units do to it]]
<p>The algorithm never saw the species. In grams and millimetres it sorts almost only by weight, because grams are large numbers. With all columns on one scale it finds the 123 Gentoo penguins without a mistake, and puts 29 of the 219 others on the wrong side.</p>
<h2>The distance that knows the shape</h2>
[[eq:d^2(\mathbf{x})=(\mathbf{x}-\mathbf{m})^\top S^{-1}(\mathbf{x}-\mathbf{m})||Distance from the centre, measured in the spread of the cloud in that direction.]]
<p>$S$ is the covariance matrix. In a bell-shaped cloud with $p$ columns, $d^2$ follows a chi-square distribution with $p$ degrees of freedom. So you can say how many strangers luck alone would give you.</p>
<h2>What it assumes, and when it fails</h2>
<ul><li>k-means looks for <b>round</b> groups of similar size. Rings, long shapes and groups of very different size are cut wrongly.</li><li>Every column counts. Ten useless columns can drown two good ones.</li><li>One extreme point can pull a centre away, because distances are squared.</li></ul>
<h2>Exercises</h2>
[[ex:Start k-means for 1, 2, 3, 8, 9, 10 with the centres 3 and 8. What happens?||1, 2, 3 go to the first centre and 8, 9, 10 to the second. The means are 2 and 9, and it stops. A better start needs fewer steps. Here the end is the same.]]
[[ex:Why does the smallest J not tell you the right number of groups?||J falls with every additional group and reaches 0 when each point has its own. You need a measure that also punishes groups that lie close together, or a comparison with data without groups.]]
[[ex:A table has income in euros and age in years. What does k-means do if you leave the units as they are?||It sorts almost only by income, because differences of thousands outweigh differences of tens. Standardise first, or say why one euro should count as much as one year.]]''',
discover=r'''
<h2>The question</h2>
<p>The file has 342 penguins with four complete measurements, from three islands of Antarctica. Suppose nobody had told you that there are three species. Would the measurements tell you?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Which columns?</b> Bill length and depth, flipper and weight. Not the island: it would give the answer away.</li><li><b>What is the comparison?</b> Noise with the same spread and the same links between the columns, but without groups.</li><li><b>What would convince you?</b> A silhouette clearly above that of the noise.</li></ol>
[[code:d7_2||The same question to penguins and to noise]]
<h2>Read the result carefully</h2>
<p>For every number of groups the penguins do better than the noise. There <b>is</b> structure. But the best value belongs to <b>two</b> groups, 0.53, not to three, 0.45. Biologists count three species. These four measurements shout “Gentoo and the others”, and only whisper about the rest.</p>
<p>And look at the last column. Pure noise still reaches 0.37 for two groups. Without the comparison, somebody would have published it.</p>
<h2>Try to break it</h2>
[[code:d7_3||The strangest penguins]]
<p>One bird lies beyond the limit, and luck alone would give about a third of one. It is a female Chinstrap with a bill of 58.0 mm and flippers of only 181 mm. Is that a typing error or a remarkable animal? The table cannot answer. The person who held the bird, or the original record, might.</p>
<h2>Limits</h2>
<ul><li>Females and males differ in size. Some of the structure may be sex and not species.</li><li>One region and three years.</li><li>The noise is bell-shaped. Other kinds of data without groups could look more or less grouped.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Do the analysis for females only. Do three groups now win?</li><li>Find an article that announces “types”, of customers, of voters, of sleepers. Which comparison with data without groups does it show?</li><li>Read the paper on the significance of clusters. What exactly is its idea of “no groups”?</li></ol>''',
papers=["rousseeuw1987","liu2008","gorman2014"],
film=("Five kinds of people","6 to 7 minutes",[
("0:00","An office wall. Five posters with invented customers: the Dreamer, the Saver, the Hunter, the Skipper, the Guest.","Five kinds of people buy here. The computer found them."),
("0:45","Behind the posters: a cloud of points. Five flags fall into it. The points walk, the flags move.","Go to the nearest flag. Move the flag to the middle. Again."),
("1:50","The same flags fall into snow on a dead television channel. Five neat pieces.","This is noise. It has five kinds of people too."),
("2:50","Antarctica. 342 penguins, seen from high above, sort themselves by numbers. One group leaves clearly. Two stay mixed.","Here, something is really there. But not what the books say. Not quite."),
("4:10","The scale changes from grams to kilograms, and the groups dissolve and form again.","The birds did not change. The units did."),
("5:10","One bird stands alone, with a very long bill.","And who is this? A mistake, or a discovery?"),
("6:00","The posters again. One hand takes them down, one after another.","Ask for groups, and you will get groups. Ask first what noise would give you."),
]),quiz="")

L["e2"]=dict(
lead="One row in a billion, found in a few thousandths of a second. Not because the computer reads fast, but because it reads almost nothing. The trick is older than computers: it is in every dictionary.",
data=["diamonds.csv"],
understand=r'''
<h2>Two ways to find a word</h2>
<p>You look for “penguin” in a dictionary with a thousand pages. You could start on page one and read. On average you would need five hundred pages. Nobody does that. You open the book near the middle, see “m”, and know that half of the book is out of the question. A few more steps and you are there.</p>
<p>That only works because the words are in <b>order</b>. Now look for all words with seven letters in the same dictionary. The order does not help. You have to read everything.</p>
<h2>A database reads pages</h2>
<p>A table lies on the disk in blocks, called pages. Each holds perhaps a hundred rows, and fetching a page takes far longer than looking at the rows in it. So what counts is the number of pages, not the number of rows.</p>
<p>An <b>index</b> is a second, sorted list: value, and where the row lies. On top of it stands a list of the lists, and on top of that perhaps another one. You start at the top. Each page sends you to one of hundreds of others. This tree is called a <b>B-tree</b>.</p>
[[sim:btree]]
<h2>Nothing is free</h2>
<p>The index takes up space. And every new row must be entered in every index, at the right place. A table with ten indexes is quick to read and slow to write. If you want most of the rows anyway, the index even makes reading slower, because you jump back and forth instead of simply reading on.</p>
<h2>Three things people get wrong</h2>
[[mis:An index makes a query faster.||Only if it picks out few rows. For half of the table, reading everything is quicker, and a good database notices that itself.
More memory and a faster processor solve it.||They make a full read perhaps ten times as fast. A tree makes it thousands of times shorter.
There is an index on the column, so it is used.||Not if you calculate with the column. “weight · 100 = 123” cannot be looked up in a list sorted by weight.]]''',
master=r'''
<h2>How tall is the tree?</h2>
<p>Let each page point to $m$ others. One level reaches $m$ pages, two levels $m^2$, and so on. To reach $n$ entries you need</p>
[[eq:h=\lceil\log_m n\rceil||The number of times you must multiply m by itself to get at least n, rounded up.]]
[[sym:n||number of entries
m||entries on one page, often some hundreds
h||pages read from the top to the entry]]
<p>With $m=200$ and a billion entries, $\log_{200}10^9=9/\log_{10}200\approx3.91$, so four pages. A full read of the same list takes $10^9/200=5$ million. And if the table grows to two hundred billion, the tree needs just <b>one</b> page more.</p>
[[code:e2_1||A search tree in twenty lines]]
<h2>When is the index worth it?</h2>
<p>Suppose a share $s$ of the $n$ rows fits, and $r$ rows lie on one page. In the worst case each of these rows lies on another page.</p>
[[eq:\underbrace{h+s\,n}_{\text{with the index}}\quad\text{against}\quad\underbrace{n/r}_{\text{reading everything}}||Climb the tree and fetch each row on its own, or simply read all pages.]]
<p>For large tables the two are equal at about $s=1/r$. With 100 rows on a page, an index is worth it only for queries that pick out less than about 1% of the rows. This is a rule of thumb. If the rows happen to lie in the order of the index, or fetching the next page is much cheaper than jumping, the limit moves.</p>
<h2>Ask the database what it plans</h2>
<p>Before it runs a query, a database chooses a plan. You can read it. SCAN means: read everything. SEARCH means: use the tree.</p>
[[code:e2_2||The same question, four plans]]
<p>The index is ignored as soon as the condition hides the column inside a calculation. And if the index already contains every column that the question needs, the table itself is never opened. That is a <b>covering</b> index.</p>
<h2>How a tree stays flat</h2>
<p>When a page is full and one more entry arrives, it is split into two half-full pages, and the page above gets one more pointer. If that one is full, it is split as well. Only when the top page splits does the tree become taller. That happens to all branches at the same moment, so all leaves are always equally deep.</p>
<p>Other databases make another choice. A log-structured store collects new rows in memory, writes them out in sorted blocks and merges the blocks later. It writes faster, and pays for that when reading, because one key may be in several blocks.</p>
<h2>Exercises</h2>
[[ex:A tree has 100 entries on each page. How many pages do you read for one entry among 5 million?||log₁₀₀ of 5,000,000 is 6.7 / 2 = 3.35, so 4 pages.]]
[[ex:A table has 1 million rows, 50 on each page. A query fits 40,000 rows, scattered at random. Index or full read?||A full read costs 20,000 pages. The index costs up to 40,000 plus the tree. Even if some rows share a page, the full read is about as good or better, and it is simpler.]]
[[ex:There is an index on (last name, first name). Which of these can use it: all people named Khan; all people with the first name Maya; Maya Khan?||Khan and Maya Khan. For the first name alone it is useless, like a phone book: the Mayas are scattered over all last names.]]''',
discover=r'''
<h2>The question</h2>
<p>What does an index really cost, and which columns deserve one? The file has 53,940 diamonds with their weight, cut, colour, clarity and price.</p>
<h2>Decide before you measure</h2>
<ol><li><b>Measure what?</b> Not seconds. They depend on your machine, on other programs and on what is still in memory. Pages are the same for everybody with the same software.</li><li><b>Which columns?</b> One with many different values, and one with few.</li><li><b>What do you expect?</b> Write down a guess for the extra space in percent before you run it.</li></ol>
[[code:e2_3||The price of an index, in pages]]
<h2>Read the result carefully</h2>
<p>One index on one column needs more than a fifth of the space of the whole table. Five of them almost double it. That surprises most people, because an index “only” holds one column. But it also holds a pointer for every row.</p>
<p>The second part shows who deserves one. A single price fits about 5 diamonds on average, a single weight about 198, and a single cut more than ten thousand. An index on the cut costs almost as much as one on the weight, and would hardly ever be used on its own: to fetch a fifth of all rows, one reads the table.</p>
<h2>Try to break it</h2>
<ul><li>The average hides a lot. Many diamonds weigh exactly 1.00 or 0.30 carats. Count the rows for the most frequent weight. Would you still use the index for that one?</li><li>Ask for the plan of <code>WHERE cut = 'Fair'</code> with an index on the cut. Fair is rare. Does the database know that?</li></ul>
<h2>Limits</h2>
<ul><li>This is SQLite, one file and one user. Large servers store rows differently, but the arithmetic of the tree is the same.</li><li>The table is small enough to fit into memory, where jumping is cheap.</li><li>Only reading and space were looked at. The cost of writing grows with every index too.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write a program that adds 10,000 rows to a table with 0, 1 and 5 indexes. Measure it ten times each. How much do the ten results differ among themselves?</li><li>Take an app that you use. Which three questions does it ask its database most often? Design at most two indexes for them.</li><li>Read the paper on B-trees and the one on log-structured trees. For which kind of work would you choose each?</li></ol>''',
papers=["bayer1972","comer1979","oneil1996"],
film=("Almost nothing","5 to 6 minutes",[
("0:00","A warehouse with a billion drawers. A person with a lamp opens the first one. Then the second.","One of these drawers is yours. At one second for each, you will be done in thirty-one years."),
("0:50","The same warehouse. Above the entrance hangs a sign with two hundred names and arrows. Behind each arrow, another sign.","Or you could read four signs."),
("1:50","A dictionary falls open. m. p. pe. The page stops.","The secret is not speed. The secret is order."),
("2:40","A page fills up, letter by letter, and splits into two. The sign above it gets one more arrow.","A full page becomes two. That is all it needs to grow for ever."),
("3:40","Somebody asks for every second drawer. The person runs through the hall, up and down, with the list in hand, and is slower than the one who simply walks along.","But ask for half of everything, and the signs only get in your way."),
("4:50","The hall at night. Four signs glow, a billion drawers are dark.","The fastest work is the work you do not do."),
]),quiz="")

L["p2"]=dict(
lead="In 1954, more than a million children in the USA took part in a trial of a vaccine against polio. In a part of the country the organisers let a coin decide. In another part they did not. Both parts are in one small table, and it shows why the coin was worth the trouble.",
data=["polio.csv"],
understand=r'''
<h2>Two groups that were never alike</h2>
<p>A new treatment is offered to everybody. Some take it, some do not. A year later those who took it are healthier. Did it work?</p>
<p>Think about who says yes. People with time, with money, with a doctor they trust. Or the opposite: people who are already worried because they are ill. In both cases the groups differed <b>before</b> the first dose. What you see a year later is the treatment and that difference, mixed together.</p>
<h2>What the coin does</h2>
<p>Let a coin decide, and rich and poor, careful and careless, ill and healthy fall on both sides alike, apart from luck. That also holds for everything you forgot to ask about. And luck can be calculated.</p>
<p>A second trick belongs to it: the others get an injection too, with salt water. Then nobody knows who had the vaccine, neither the child, nor the parents, nor the doctor who has to decide whether a stiff neck is polio.</p>
[[sim:trial]]
<h2>The illness that preferred the careful</h2>
<p>Polio had a strange habit. It struck children from better-off families harder. Where hygiene was poor, babies often met the virus early, while they were still protected by their mothers, and were immune afterwards. The families who agreed to the trial were on average better off. So the volunteers had a <b>higher</b> risk than those who refused, before anybody was vaccinated.</p>
<h2>Three things people get wrong</h2>
[[mis:Those who were vaccinated did better, so the vaccine works.||First ask who was vaccinated. In this story the comparison without a coin was unfair to the vaccine. In others it flatters.
71% fewer cases means that 71 of 100 children were saved.||It means 71% of a small number. Here about 41 cases fewer among 100,000 children.
More people survive five years after the diagnosis, so the treatment has improved.||Perhaps only the diagnosis comes earlier. Then people know for longer, and do not live longer.]]''',
master=r'''
<h2>Three numbers for one effect</h2>
<p>Let $p_1$ be the risk with the treatment and $p_0$ the risk without.</p>
[[eq:\text{RD}=p_0-p_1,\qquad \text{RR}=\frac{p_1}{p_0},\qquad \text{NNT}=\frac{1}{p_0-p_1}||How many cases fewer, by which factor the risk changes, and how many people must be treated so that one of them benefits.]]
[[sym:\text{RD}||risk difference. It tells you what the treatment is worth for everybody together
\text{RR}||risk ratio. It often stays similar from one place to another, and always sounds more impressive
\text{NNT}||number needed to treat. For a vaccine: number needed to vaccinate]]
<h2>The trial by hand</h2>
<p>33 of 200,745 vaccinated children were paralysed by polio, and 115 of 201,229 with the placebo. That is $16.4$ and $57.1$ for each 100,000. The difference is $40.7$, the ratio is $16.4/57.1=0.29$, so 71% fewer cases. To prevent one case, $100{,}000/40.7\approx 2{,}456$ children had to be vaccinated.</p>
<h2>How sure is that?</h2>
<p>For rare events, the logarithm of the ratio behaves well. Its standard error needs only the counts:</p>
[[eq:\text{SE}\big(\ln \text{RR}\big)=\sqrt{\frac1a-\frac1{n_1}+\frac1b-\frac1{n_0}}||The numbers of cases, a and b, decide almost alone. The hundred thousands of healthy children hardly help.]]
<p>With $a=33$ and $b=115$ this is about $0.20$. Two standard errors around $\ln 0.29$, turned back, give a ratio between 0.20 and 0.42.</p>
[[code:p2_1||The whole table]]
[[code:p2_2||Three comparisons, one with a coin]]
<h2>Survival after a diagnosis is a trap</h2>
<p>Suppose an illness kills everybody at the age of 70, whatever is done. With symptoms it is found at 67. Nobody survives five years after that. With a test it is found at 60. Now everybody does. Not one day of life was gained. This is <b>lead time</b>. A test also finds slow illnesses more often than fast ones, because they can be found for longer. That is <b>length bias</b>.</p>
[[code:p2_3||A test that helps nobody and looks brilliant]]
<p>In this invented world the test changes nothing. Yet 70% of those it finds are alive after five years, against 5% of the others. The fair number is the last one: how many of <b>all</b> people die, with and without the offer of the test.</p>
<h2>What you must believe</h2>
<ul><li>The coin was really followed, and people are counted in the group they were given to, even if they stopped.</li><li>Cases were looked for equally hard on both sides. That is what the placebo is for.</li><li>The people in the trial resemble those you want to help.</li></ul>
<h2>Exercises</h2>
[[ex:A drug lowers the risk of a heart attack from 2% to 1.5% in five years. Give all three numbers.||RD = 0.5 points, RR = 0.75, so 25% less, and NNT = 1/0.005 = 200 people for five years.]]
[[ex:In one city, survival after a certain diagnosis rose from 60% to 90% in ten years, while just as many people as before died of the illness. What happened?||Most likely the illness is now found earlier, or harmless cases are found that would never have been noticed. The number of deaths is the honest one, and it did not move.]]
[[ex:Why was a trial with 2,000 children impossible in 1954?||With a risk of about 57 in 100,000, one would expect less than one case among the 1,000 children without the vaccine. Nothing can be learned from that. Rare events need very many people.]]''',
discover=r'''
<h2>The question</h2>
<p>The table holds two experiments from the same year. In one, a coin decided between vaccine and salt water. In the other, children of the second grade were offered the vaccine and compared with the first and third grade, who were not. What would you have concluded if there had been only the second one?</p>
<h2>Draw first</h2>
<p>Income influences whether a family agrees. Income also influences the risk of polio. So there is an open back door between vaccination and illness in the second experiment. In the first one the coin closes it, because income has no influence on a coin.</p>
<h2>Read the result carefully</h2>
<p>With the coin: 71% fewer cases. Without it: 62%. Both say that the vaccine works. But the second one is too modest, and it is clear why. The comparison group contained everybody, also the children of families who would have refused, and they had a lower risk.</p>
<p>The third comparison shows it. The placebo group received salt water, and the families who refused received nothing. Neither did anything against polio. Still the volunteers had 1.6 times the risk. That is no effect of salt water. It is the difference between two kinds of families, made visible.</p>
<h2>Try to break it</h2>
<ul><li>What if there had been no coin and the vaccine had only had a small effect? Take a true ratio of 0.8, give the volunteers 1.6 times the risk of the others, and calculate what the unfair comparison with those who refused would show.</li><li>Children with incomplete vaccination are in their own rows. Add them to the vaccinated group. Does the result change? Which way of counting is more honest?</li></ul>
<h2>Limits</h2>
<ul><li>The table counts paralytic polio only.</li><li>One season. How long the protection lasts is not in it.</li><li>In the second experiment doctors knew who was vaccinated. That may have changed some diagnoses.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find a health headline with a percentage. Look up the study and calculate the difference for each 100,000 people. Which number would you print?</li><li>Is it fair to give half of the children salt water when you hope that the vaccine works? Write the best argument for both sides. Read how the organisers argued in 1954.</li><li>Look for a screening programme in your country. Is its success reported as survival or as deaths?</li></ol>
<p class="note">This lesson explains how evidence is read. It is not medical advice. For your own health, ask a doctor.</p>''',
papers=["francis1955","dawson2004","welch2000"],
film=("The coin","7 to 8 minutes",[
("0:00","Summer 1952. An empty swimming pool. A rope hangs across the entrance.","In that summer, parents were afraid of water, of crowds, of a stiff neck in the morning."),
("1:00","Rows of small glass bottles. Half of them have a code that nobody in the room can read.","Half of them hold a vaccine. The other half hold salt water. No one here knows which."),
("2:10","Two maps of the country. In one part a coin turns in the air. In the other, a teacher points at the second grade.","Two ways to find out. One of them is much more expensive."),
("3:20","Two streets. In one the houses have gardens. In the other, children play in the water of a broken pipe.","The illness liked clean houses. And clean houses said yes."),
("4:40","Three columns rise: vaccine, salt water, refused. The middle one is the highest.","Salt water did not make anyone ill. Look who took it."),
("6:00","The coin lands. Behind it, gardens and pipes fall on both sides alike.","The coin knows nothing. That is why it is fair."),
("7:10","The pool again, a few summers later. Noise. Water.","Forty-one in a hundred thousand. Count them."),
]),quiz="")

L["t3"]=dict(
lead="You are not going to be fooled by a stupid person. You are going to be fooled by somebody who knows exactly what you find convincing, who is with you day and night and means well. This lesson is about that person, and about rules that hold even when you are clever.",
data=["cv.csv"],
understand=r'''
<h2>A game with three numbers</h2>
<p>I have a rule for three numbers. The numbers <b>2, 4, 6</b> fit it. You may ask about as many other triples as you like, and I say yes or no. When you are sure, tell me the rule.</p>
<p>Most people try 8, 10, 12. Yes. Then 20, 22, 24. Yes. Then 100, 102, 104. Yes. “Even numbers, going up by two!” No. The rule was only: <b>each number is larger than the one before</b>.</p>
<p>Three times yes, and nothing learned. Every triple was chosen because it fitted the idea. Nobody asked 1, 2, 3, because it felt like asking for a no. But only a question that <b>could</b> get a no from your idea can teach you something.</p>
<h2>The garden with many paths</h2>
<p>The same thing happens with data, only more politely. The first analysis shows nothing. Perhaps two strange values are in the way? Perhaps the effect is only there for women? Or in the other question? Every step has a good reason. At the end stands a result, and you honestly believe that you tested one idea.</p>
[[sim:paths]]
<h2>Why clever people are not safe</h2>
<p>If you are good at finding reasons, you find more of them, for your own side too. Knowing the names of the biases helps little. What helps is to decide things <b>before</b> you see the answer, and to let others look who would like you to be wrong.</p>
<h2>Three things people get wrong</h2>
[[mis:I looked at it from many sides, and it held up.||Did you count the sides on which it did not? Many looks make a false alarm more likely, not less.
I would have noticed if I had been biased.||From the inside, a bias feels like seeing clearly. That is what makes it one.
Then nothing can be believed.||The opposite. A claim that could have failed easily and did not has earned trust. That is how we got vaccines and maps.]]''',
master=r'''
<h2>What a test is worth</h2>
<p>You have an idea $H$ and an alternative $A$. A new observation $E$ changes your odds by one factor:</p>
[[eq:\frac{P(H\mid E)}{P(A\mid E)}=\frac{P(E\mid H)}{P(E\mid A)}\cdot\frac{P(H)}{P(A)}||New odds are the old odds times how much better your idea predicted what happened.]]
<p>In the game, $H$ is “goes up by two” and $A$ is “goes up”. The triple 8, 10, 12 gets a yes under both. The factor is $1/1=1$. You learn <b>nothing</b>, however good the yes feels. For 1, 2, 3 the idea $H$ predicts no and $A$ predicts yes. Whatever the answer is, one of the two is finished.</p>
<p>So before you look, ask: would I expect this result also if I were wrong? If yes, it is no evidence.</p>
<h2>How many chances did you have?</h2>
<p>Each honest test of nothing raises a false alarm with a chance of 5%. With $k$ independent tries</p>
[[eq:P(\text{at least one false alarm})=1-0.95^{\,k}||One minus the chance that all k tries stay silent.]]
<p>For $k=20$ that is 64%. The paths through one data set are not independent, because they share the same people. So it grows more slowly, but it grows:</p>
[[code:t3_1||24 reasonable ways to analyse nothing]]
<p>Three outcomes, four groups of people, with and without the extreme values: 24 paths. None of them is silly. If you stick to the first plan, 5% of the studies raise a false alarm. If you are free to choose afterwards, 36% do. Independent tries would have given $1-0.95^{24}=71\%$.</p>
<h2>Four habits that work</h2>
<ul><li><b>Write the plan first.</b> Which outcome, which people, which test, what counts as a no. With a date on it.</li><li><b>Search here, confirm there.</b> Divide the data. Try anything you like in one half. Test the one idea that is left in the other, once.</li><li><b>Report all paths.</b> “We tried 24, and three showed something” is an honest sentence.</li><li><b>Look for the no.</b> Ask what would change your mind, and then go and look exactly there.</li></ul>
<h2>Exercises</h2>
[[ex:You believe that your cat knows when you come home. Every evening it sits at the door when you arrive. Which observation is missing?||How often it sits there when you do not arrive. If it is always at the door at six, it would also be there under the other explanation, and the evenings tell you nothing. A camera, and coming home at odd times, could give a no.]]
[[ex:A colleague tests 10 independent ideas at the 5% level and finds one “significant” result. How surprising is that if all ten are wrong?||Not surprising. 1 − 0.95¹⁰ = 40%. It happens in four of ten such studies.]]
[[ex:Your friend says the stars influence character, and names five people who fit. What do you ask for?||How many people were looked at, and how many did not fit. And whether somebody who does not know the birthdays would describe the same characters.]]''',
discover=r'''
<h2>The question</h2>
<p>In a famous experiment, 4,870 invented CVs were sent to employers. They differed at random in one thing: whether the name sounded white or black. CVs with white names were called back more often, by 3.2 points. This result was planned. Now do what everybody would like to do: find out <b>where</b> the gap is largest.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Search here, confirm there.</b> One random half of the CVs for searching, the other half stays closed.</li><li><b>Where do we search?</b> In all groups made of one or two of four columns: experience, honours, e-mail address, gender.</li><li><b>What do you expect?</b> Write down how large you think the gap of the best group will be in the second half.</li></ol>
[[code:t3_2||Search in one half, look again in the other]]
<h2>Read the result carefully</h2>
<p>In the first half there is a sensation: men with ten or more years of experience, a gap of 16.4 points, five times as large as for everybody. One can even think of a reason. In the second half it is 1.3.</p>
<p>All five of the best groups shrink. They were not found because they are special. They were found because luck was on their side in this half, and luck does not move with them to the other.</p>
[[code:t3_3||Was that only bad luck with one split?]]
<p>No. In 40 different splits the best group shows 11.0 points on average where it was found, and 2.6 where it was not. That is no more than the gap for all CVs. The search found nothing but luck.</p>
<h2>What stays</h2>
<p>The gap of 3.2 points for everybody was the question of the experiment, before the first letter was sent. It does not lose anything by this. What falls is the story that was added afterwards.</p>
<h2>Limits</h2>
<ul><li>Half of the data also means half of the certainty. A real difference between groups could be missed.</li><li>We searched 39 groups. With another list of groups the numbers would differ a little, and the pattern would not.</li><li>The file does not contain the city or the type of job.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Play the game with three numbers with five people. Write down how often they ask something that their own idea forbids.</li><li>Take a strong opinion of yours. Write down, today and with the date, what you would have to see to give it up. Look at the note in three months.</li><li>In a study named below, 29 teams analysed the same data. Before you read it, guess how far apart their answers were.</li></ol>''',
papers=["wason1960","klayman1987","simmons2011","silberzahn2018","bertrand2004"],
film=("Yes, yes, yes","6 to 7 minutes",[
("0:00","A table, two chairs, a card with three numbers: 2, 4, 6.","These three fit my rule. Find it."),
("0:35","Different people, the same chair. 8, 10, 12. A green light. 20, 22, 24. Green. Smiles.","Yes. Yes. Yes. It feels like knowledge."),
("1:40","One woman hesitates and writes 6, 4, 2. A red light. She smiles for the first time.","The only person who has learned something was told no."),
("2:40","A garden at night, seen from above. A lamp walks along a path, meets a fork, turns, meets another fork. Behind it, 23 dark paths.","Every turn had a good reason. At the end you only remember one way."),
("4:00","4,870 envelopes fall and divide into two piles. In the left one, a corner glows.","Here it is. Sixteen points."),
("4:50","The same corner of the right pile. It is dark.","Here it should be."),
("6:00","The card with the three numbers. A hand turns it round. On the back: larger than the one before.","Do not ask whether you are right. Ask how you would find out that you are not."),
]),quiz="")

L["s8"]=dict(
lead="A price can be any amount. A yes or no is one of two things. A count is never negative and never a half. It looks as if each needs its own method, and many books give them three chapters. Inside, all three are the same straight line. Only the last step is different.",
data=["diamonds.csv","orings.csv","fish.csv"],
understand=r'''
<h2>Three questions about tomorrow</h2>
<p>Amina sells cold juice from a cart. The forecast gives her the temperature, and she has three questions. How much money will come in? Will she sell out, yes or no? How many customers will stop?</p>
<p>She has a notebook. At 20 degrees 20 customers came, at 30 degrees 80. So she draws a line: six more for each degree. What happens at 15 degrees? The line says <b>minus ten</b> customers.</p>
<p>The question about selling out fares no better. If she sold out on 35% of the days with 20 degrees and on 85% of those with 30, a straight line promises 110% at 35 degrees.</p>
<h2>Keep the line, bend the answer</h2>
<p>The idea of the line is good: warmer is more, and each degree counts the same. The mistake is only in what we let the line say directly. So let it run inside, where nobody sees it, and send its result through a bend that allows only possible answers.</p>
<ul><li><b>How much:</b> no bend. The line itself is the answer.</li><li><b>Yes or no:</b> a bend shaped like an S. It comes close to 0% and 100% and never crosses them.</li><li><b>How many:</b> a bend that rises faster and faster and never falls below zero.</li></ul>
<p>With the third bend, the same step always <b>multiplies</b>. From 20 to 30 degrees the customers went from 20 to 80, so ten degrees mean four times as many and five degrees mean twice as many. At 15 degrees the bent line expects 10 customers. That is a quiet day, but a possible one.</p>
[[sim:glm]]
<h2>When is a line good?</h2>
<p>For each day, take what happened minus what the line expected. That is the <b>leftover</b>. A good line has leftovers that cancel: too high as often and as far as too low. And they must cancel for a second time when each is weighed by how warm the day was, otherwise the line is tilted. These two balances find the best line for all three questions. In the experiment you can do it by hand.</p>
<h2>Three things people get wrong</h2>
[[mis:My data are not on a straight line, so I cannot use regression.||The line only has to be straight on the inside. The bend comes afterwards.
The slope of a yes-or-no model says by how many points the chance rises.||It says by what factor the odds change. In points, the same step is large in the middle and tiny near 0% and 100%.
The bend makes forecasts safe outside the data.||It only rules out the impossible. At 40 degrees Amina’s bent line expects 320 customers. That is possible, and may still be nonsense.]]''',
master=r'''
<h2>Three parts</h2>
<p>A <b>generalized linear model</b> has a line, a bend and a wobble.</p>
[[eq:g(\mu_i)=\eta_i=\beta_0+\beta_1x_{i1}+\dots+\beta_px_{ip},\qquad \operatorname{Var}(y_i)=\phi\,V(\mu_i)||A function g of the average is a straight line. And the average decides how far single answers scatter around it.]]
[[sym:\mu_i||the average answer that the model expects for row i
\eta_i||the value of the line for row i. It may be any number
g||the link: it leads from the average to the line. The bend leads back
V(\mu)||how the scatter depends on the average
\phi||a factor for the size of the scatter. It is 1 for a yes or no, and for counts that follow the Poisson distribution]]
[[table:Three members of the family, each with its natural link||Answer|Link g(μ)|Bend back|Scatter V(μ)|One step more in x||How much|μ|η|1|adds β||Yes or no|ln(μ / (1 − μ))|1 / (1 + e<sup>−η</sup>)|μ(1 − μ)|multiplies the odds by e<sup>β</sup>||How many|ln μ|e<sup>η</sup>|μ|multiplies the average by e<sup>β</sup>]]
<h2>Odds, in one row of numbers</h2>
<p>The <b>odds</b> are the chance of a yes divided by the chance of a no. Let each step double them, so $\beta=\ln 2\approx0.69$. Odds of 1 to 4, 1 to 2, 1 to 1, 2 to 1 and 4 to 1 are chances of 20%, 33%, 50%, 67% and 80%. The factor is always 2. The gain in points is 13, 17, 17 and 13. That is the S. With more than two possible answers, the same idea becomes the softmax, which you find under “Look up”.</p>
<h2>Counts need to know how long you looked</h2>
<p>A crossing had 12 accidents in 3 years, another one 10 in 5 years. The numbers are close, the dangers are not: 4 a year against 2. So model the average as time $T_i$ multiplied by a rate:</p>
[[eq:\ln\mu_i=\ln T_i+\beta_0+\beta_1x_i||The logarithm of what you watched goes in with a fixed weight of 1. It is not estimated. This part is called the offset.]]
<p>With $x=0$ for the first crossing and $x=1$ for the second, $\beta_0=\ln4\approx1.39$ and $\beta_1=\ln(2/4)\approx-0.69$. Turned back: half the rate.</p>
<h2>Why one recipe fits all three</h2>
<p>Choose the line that makes the data most likely. For one row, the part of the log-likelihood that depends on the line is</p>
[[eq:\ell_i=\begin{cases}-\tfrac12(y_i-\eta_i)^2&\text{how much}\\ y_i\eta_i-\ln(1+e^{\eta_i})&\text{yes or no}\\ y_i\eta_i-e^{\eta_i}&\text{how many}\end{cases}||Three formulas that look different, for scatter of size 1.]]
<p>Now ask how $\ell_i$ changes when the line goes up a little. The three derivatives are $y_i-\eta_i,$ then $y_i-\tfrac{1}{1+e^{-\eta_i}}$ and $y_i-e^{\eta_i}$. Look at them again. It is three times the same: <b>what happened minus what was expected</b>. At the top the sum has to be zero, for the constant and for every column:</p>
[[eq:\sum_i (y_i-\mu_i)=0,\qquad \sum_i (y_i-\mu_i)\,x_{ij}=0||The leftovers cancel, also when each is weighed by its x.]]
<p>The second derivative of $\ell_i$ is $-V(\mu_i)$, and $V$ is never negative. So the hill has no second top on which one could get stuck. We climb it with Newton’s method, where $W$ is the diagonal matrix of the values $V(\mu_i)$:</p>
[[eq:\boldsymbol\beta_{\text{new}}=\boldsymbol\beta+(X^\top WX)^{-1}X^\top(\mathbf{y}-\boldsymbol\mu)||Take the leftovers, find the step that would cancel them, go there, look again.]]
<p>If there is no bend, the first step already arrives, and the second only confirms it. That is ordinary least squares.</p>
[[code:s8_1||One function for a price, a yes or no and a count]]
<p>For the diamonds we took the logarithm of the price first, because prices also multiply. Twice the weight goes with about 3.2 times the price. Each additional degree Fahrenheit multiplied the odds of damaged rings by 0.79. And each 1,000 metres further down, only 39% of the fish were left for the same area.</p>
<h2>A line that says 175%</h2>
<p>Before the space shuttle Challenger was lost in January 1986, there had been 23 flights with a record of the rubber rings that seal the rockets. On seven of them, rings showed damage. On the day of the accident it was colder than at any start before, about 31 °F, which is just below freezing.</p>
[[code:s8_2||Straight and bent, inside the data and far outside]]
<p>The straight line promises a chance of 175% in the cold and of minus 12% in the warmth. The bent line stays possible. But look at the interval for 31 °F. It begins at 48%. No flight had started below 53 °F, so the model cannot be sure of its 99.96%. It can say something else: nothing in these data suggested that the cold was safe.</p>
<h2>What you must believe</h2>
<ul><li><b>The line is straight on the scale of the link.</b> Plot the leftovers against every x. A pattern means no.</li><li><b>The rows do not depend on each other.</b></li><li><b>The scatter follows the average as stated.</b> With counts this fails all the time. Compare</li></ul>
[[eq:\hat\phi=\frac{1}{n-k}\sum_i\frac{(y_i-\hat\mu_i)^2}{V(\hat\mu_i)}||The scatter that is there, divided by the scatter the model promised. n rows, k estimated numbers.]]
<p>Near 1 all is well. Far above 1 the counts are <b>overdispersed</b>: the averages may still be fine, but the intervals are far too narrow. You will see an extreme case in the next level.</p>
<h2>Exercises</h2>
[[ex:For Amina the odds of selling out double with each degree. At 24 degrees the chance is 20%. What is it at 26 and at 27 degrees?||20% are odds of 1 to 4. Two degrees more: times 4, so 1 to 1, which is 50%. At 27 degrees 2 to 1, which is 67%.]]
[[ex:One hospital had 30 falls in 10,000 patient days, another 24 falls in 6,000. Which one looks safer, and what is β₁ for the second one?||The first one: 3 falls for each 1,000 days against 4. The factor is 4/3 = 1.33, so β₁ = ln 1.33 = 0.29. The raw counts would have told you the opposite.]]
[[ex:Two diamonds cost 100 and 400. Average the logarithms and turn back. Then average the prices. Why are the results different, and which one does a shop need for its budget?||Turning back the average of the logarithms gives 200, the average price is 250. A line for the logarithm of the price describes a typical price. A model with a logarithm as its link describes the average price. For a budget you need the average, because it can be multiplied by the number of diamonds.]]''',
discover=r'''
<h2>The question</h2>
<p>Scientists pulled nets over the sea floor of the north-east Atlantic, 97 times between 1977 and 1989 and 50 times between 2000 and 2002. In between, commercial fishing had moved into deeper water. The authors of the study write that it reached down to about 1,600 metres. Did the number of fish fall only where the boats fish, or also below?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is counted, and for how much?</b> All fish in a net, whatever the species. The nets swept very different areas, so the logarithm of the area is the offset.</li><li><b>Compare what?</b> The two periods at the same depth, in three zones: down to 1,600 metres, from there to 2,500, and below. The limits come from the study itself.</li><li><b>How sure?</b> Calculate two intervals. One trusts that the scatter is that of a Poisson count. The other uses the scatter that is really there.</li></ol>
[[code:s8_3||Three zones, two kinds of certainty]]
<h2>Read the result carefully</h2>
<p>In the zone of the boats there were 44% fewer fish after 2000. In the zone below, which according to the study no commercial net reached, there were 57% fewer. In both, the careful interval stays below 1, in the first zone only just.</p>
<p>Now the deepest zone. The trusting interval runs from 1.02 to 1.17. It says that there are more fish than before, and that luck is excluded. The careful one runs from 0.73 to 1.64, so anything between a quarter fewer and two thirds more is possible. The honest answer is: we do not know.</p>
<p>The column “wobble” explains it. The counts scatter 26 to 213 times as much as a Poisson count would. Many fish live in groups, and a net catches a whole group or none of it. Species, season and place also differ, and the model does not know them. Whoever ignores that gets an interval for all trawls that is about 14 times too narrow, and discoveries that are none.</p>
<h2>What the numbers do not say</h2>
<p>That fishing was the cause. The study argues for it: the decline was larger in species that live at least partly at the depths that are fished, and changes in the food supply did not seem to explain it. A fish that spends part of its life further up can be missing further down. But nobody tossed a coin here, and the two periods may differ in more than the fishing.</p>
<h2>Try to break it</h2>
<ul><li>One net from the later period held 1,230 fish, more than any other. Remove it and run the first zone again. The factor falls from 0.56 to 0.43. One net out of 51 did that.</li><li>Another member of the family, the <b>negative binomial</b> model, gives large catches less weight. In the deepest zone it finds a factor of 0.86 instead of 1.09. The direction changes, and both intervals contain 1. So this zone tells us little, either way.</li></ul>
<h2>Limits</h2>
<ul><li>We took the zones from an article that used the same trawls. So this repeats its calculation in a simpler way. It is no independent confirmation.</li><li>The article speaks of trawls from 1997 to 2002, our file of 2000 to 2002. We do not know the reason.</li><li>The file does not contain the species, the season or the ship.</li><li>Nets from one voyage may resemble each other. Then even the careful interval is too narrow.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Count something for two weeks: birds at a window, buses that are late, messages before breakfast. Write down how long you looked each time. How far is the wobble from 1?</li><li>Find an article that compares numbers of cases between cities, schools or years. What should the offset be, and is it there?</li><li>Read the paper on the shuttle. It uses the same 23 flights. Which of its conclusions would you have dared to write down the evening before the start?</li></ol>''',
papers=["nelder1972","wedderburn1974","verhoef2007","dalal1989","bailey2009"],
film=("Minus ten customers","6 to 7 minutes",[
("0:00","A juice cart on an empty square, early in the morning. A notebook with two entries. A ruler joins them and runs on, over the edge of the page.","At fifteen degrees, minus ten people will want orange juice."),
("0:45","Three cards beside the glasses: how much, yes or no, how many. The same straight line runs through all three.","Three questions. Three chapters in many books. One line."),
("1:45","The line stays straight. A sheet of glass slides over it and bends its picture: once not at all, once into an S, once into a rising curve.","Do not bend the thought. Bend the answer."),
("2:50","Points above and below the curve. Each hangs on a thread. The threads pull until the curve lies still.","What happened, minus what was expected. When these cancel, you are done. Three times the same."),
("3:50","A cold morning, white breath, a thermometer. On a sheet of paper 23 small points, the coldest far to the right of the mercury.","Nobody had ever started in such cold. The line had an answer. It should have had a question."),
("4:50","The dark sea floor. A net comes up almost empty. The next one is full.","Fish do not come one by one. Whoever counts them as if they did is certain far too early."),
("5:50","Three zones of depth. In the upper two the lights grow fewer. In the deepest one the band around the number is wide.","Fewer here. Fewer there, where no boat went. And down here, we do not know."),
("6:30","The square again, 15 degrees. Ten customers.","Ten. Not many. But people."),
]),quiz="")
