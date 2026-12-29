"""The remaining lessons, ninth part: differential equations, data in time and space, natural experiments, support vector machines, fewer dimensions. Same form as lessons11.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts11.py
L["m10"]=dict(
lead="Some laws do not say how things are, but how they change. From such a rule one can walk into the future, step by step. How far, is another question.",
data=[],
understand=r'''
<h2>Fewer boats, more sharks</h2>
<p>During the First World War, far fewer fishing boats went out on the Adriatic. After the war, the biologist Umberto D’Ancona looked through the lists of the fish markets, and found something strange. In the years with little fishing, there were not simply more fish in the nets. The share of the <b>sharks and rays</b> had risen. Why should peace in the sea help just the hunters?</p>
<p>He asked a mathematician, who was to become his father-in-law: Vito Volterra. Volterra did not know how many fish there were. But he could say <b>how their number changes</b>.</p>
<ul><li>Fish multiply. The more there are, the more are born.</li><li>Sharks eat fish. The more there are of both, the more often they meet.</li><li>Without fish, the sharks starve.</li></ul>
<h2>A rule instead of a formula</h2>
<p>This is a <b>differential equation</b>: it says for every state what happens in the next moment. One begins somewhere, asks the rule, takes a small step, and asks again. So a whole future grows out of one sentence.</p>
<p>From these three sentences follows a wave. Many fish, then many sharks, then few fish, then few sharks, and again from the beginning. And there follows the answer to D’Ancona: boats take fish <b>and</b> sharks, but the sharks also lose their food. If the boats stay away, it is the sharks who gain.</p>
[[sim:prey]]
<h2>Three things people get wrong</h2>
[[mis:A model must contain everything.||Volterra left out storms, seasons and a hundred kinds of fish. That is why one can see what the three sentences alone can do.
If the rule is known, the future is known.||Only if one also knows the beginning exactly. For some rules, a tiny mistake at the start is enough to lose everything.
The computer solves the equation.||It walks along it in steps. If they are too long, it arrives somewhere else.]]''',
master=r'''
<h2>Step by step</h2>
<p>Coffee cools the faster, the hotter it is compared with the room.</p>
[[eq:\frac{dT}{dt}=-k\,(T-T_{\text{room}})||The change of the temperature in each moment is minus k times the distance from the room.]]
<p>Leonhard Euler’s way in the 18th century: pretend for a short time that nothing changes in the rule, walk straight on, then look again.</p>
[[eq:y_{\text{new}}=y+h\cdot f(y)||Where one is, plus the length of the step times what the rule says here.]]
[[code:m10_1||Coffee, step by step]]
<p>Half as long a step makes the error about half as large: 0.594 becomes 0.295. And look at the last line. With steps of 50 minutes the coffee is at −85 degrees, then at 178, then at −216. This is not a small mistake. The steps have invented a world of their own.</p>
<h2>Look ahead before you step</h2>
[[eq:\frac{dx}{dt}=x\,(1-f)-0.1\,xy,\qquad\frac{dy}{dt}=0.02\,xy-y\,(0.6+f)||x: fish, y: sharks, f: share caught by the boats. When they meet, the fish lose and the sharks gain.]]
<p>Around 1900 Carl Runge and Wilhelm Kutta had a better idea: look at four places before each step, and take a mean of the four directions.</p>
[[code:m10_2||Fish, sharks and boats]]
<p>With simple steps the number of sharks grows from 20 to 214 in 200 years. Nothing in the rule says so. With better steps of the same length it stays at 17.4. The lower table is Volterra’s result: the more fishing, the <b>more fish</b> and the fewer sharks. Without boats a quarter are sharks, with 30% fishing only 13%.</p>
<h2>What you must believe</h2>
<ul><li><b>The present is enough.</b> Whatever matters for the next moment is in x and y. Memory does not count.</li><li><b>Everything is well mixed.</b> Each fish can meet each shark. There are no hiding places.</li><li><b>The numbers in the rule stay the same.</b></li></ul>
<h2>Exercises</h2>
[[ex:A tank holds 100 litres and loses 10% of its contents in each minute. Euler, two steps of one minute. How much is left?||100 − 10 = 90, then 90 − 9 = 81 litres.]]
[[ex:At which numbers do fish and sharks both stay as they are, without boats?||x (1 − 0.1 y) = 0 gives y = 10. And 0.02 x = 0.6 gives x = 30.]]
[[ex:With steps of 1 minute the error is 0.6. About how large is it with 0.25 minutes?||With Euler it goes with the length of the step: about 0.15.]]''',
discover=r'''
<h2>The question</h2>
<p>In the winter of 1961, Edward Lorenz let a small weather model run a second time. To save time he began in the middle and typed in a number from the printout: 0.506 instead of 0.506127. After a while the new weather had nothing to do with the old one. How much does it help, then, to measure better?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Two worlds,</b> the same rule, the same start apart from a tiny error.</li><li><b>Until when</b> does the second one tell you something about the first?</li><li><b>Guess:</b> if you measure ten times as exactly, will the forecast last ten times as long?</li></ol>
[[code:m10_3||Two worlds, one rule]]
<h2>Read the result carefully</h2>
<p>With an error of 0.1 the forecast is good until time 2, with a millionth until time 15. Each time one measures <b>ten times</b> as exactly, one gains only about <b>two or three</b> units of time. In the last step, from 10⁻⁸ to 10⁻⁹, almost nothing. The error grows like money at interest: it doubles, and doubles again.</p>
<p>So is everything lost? Look at the last two lines. Two worlds with completely different beginnings have the same spread, and both spend about half of the time on the right side. The single day cannot be known. <b>The climate can.</b></p>
<h2>Try to break it</h2>
<ul><li>Set 28 to 20 in the rule. Do the two worlds still drift apart?</li><li>Take steps of 0.01 instead of 0.005. When do you leave the path that you had before, although the start is exactly the same?</li></ul>
<h2>Limits</h2>
<ul><li>Real weather has millions of numbers, not three.</li><li>Whether real fish and sharks follow Volterra is disputed to this day. In the war, other things had changed, too: which boats went out, and what was sold.</li><li>Even our “true” path is only a calculated one.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Measure the temperature of a cup of tea every five minutes. Does the rule fit? What is your k?</li><li>Write down three sentences about how the number of people in a queue changes. What follows from them?</li><li>Which forecast in the news is about one day, and which about the climate?</li></ol>''',
papers=["volterra1926","kermack1927","lorenz1963"],film=F("Fewer boats, more sharks"),quiz="")

L["s12"]=dict(
lead="Statistics likes to believe that each value is a fresh throw. But today resembles yesterday, and here resembles next door.",
data=["nile.csv"],
understand=r'''
<h2>The river remembers</h2>
<p>For a hundred years, from 1871 to 1970, somebody wrote down how much water the Nile carried at Aswan. A hundred numbers. That sounds like a lot. But look more closely: a dry year is followed by a dry one surprisingly often. The river seems to remember.</p>
<p>So the second year tells you <b>less that is new</b> than the first one. A hundred years of the Nile are worth only about as much as <b>33 independent ones</b>.</p>
<h2>Next door</h2>
<p>It is the same in space. Fertile ground comes in patches. Houses in one street cost about the same. If it rains here, it rains in the next village. Whoever measures ten times in the same place has not got ten measurements, but one, ten times.</p>
<p>The geographer Waldo Tobler put it in one sentence in 1970: everything is related to everything else, but near things more than distant things.</p>
[[sim:river]]
<h2>Nonsense that looks certain</h2>
<p>Take two things that have nothing to do with each other, and that both wander slowly: the price of tea and the number of storks. Nearly always they seem to be related. Both have a rise here and a fall there, and somewhere they fit together. George Udny Yule asked in 1926: why do we sometimes get nonsense correlations? His answer: <b>because both remember</b>.</p>
<h2>Three things people get wrong</h2>
[[mis:More numbers are always more knowledge.||A thermometer read each second does not tell you 86,400 times as much about the climate as one read daily.
Neighbours that resemble each other are a mistake in the data.||It is often the most interesting thing in them. One can forecast with it, and fill gaps on a map.
Two curves that rise together belong together.||Two rising curves always go together. Look at the changes from year to year.]]''',
master=r'''
<h2>How alike are neighbours?</h2>
[[eq:r_k=\frac{\sum_{t}(y_t-\bar y)(y_{t+k}-\bar y)}{\sum_t(y_t-\bar y)^2}||The correlation of the series with itself, moved by k years. It is called autocorrelation.]]
[[eq:n_{\text{worth}}\approx n\,\frac{1-r_1}{1+r_1}||If each year resembles the one before with the strength r1, n years are worth only so many independent ones.]]
[[code:s12_1||A hundred years of the Nile]]
<p>With r₁ = 0.50, 100 years become 33. The uncertainty of the mean is not 17 but 29.</p>
<p>But look at the last line. Until 1898 the river carried 1,098 on average, later only 850. <b>Within</b> the two parts, neighbours hardly resemble each other: 0.12 and 0.18. So perhaps the river does not remember at all. Perhaps something changed <b>once</b>. The number 0.50 alone cannot tell the two stories apart. The picture can.</p>
<h2>Nonsense correlations, counted</h2>
[[code:s12_2||Two walks with nothing in common]]
<p>Without memory, the usual test is wrong in about 5% of the cases, as promised. With full memory, a so-called random walk, it cries “related!” in <b>78%</b>. The remedy is in the last line: look at the <b>changes</b>, and the nonsense is gone.</p>
<h2>What you must believe</h2>
<ul><li><b>The world does not change its rules.</b> For one mean to make sense, the first years must obey the same law as the last ones.</li><li><b>Distance is what counts</b>, not the direction or the place.</li><li><b>The likeness fades.</b> If it never ends, no amount of data is enough.</li></ul>
<h2>Exercises</h2>
[[ex:200 days with r1 = 0.6. How many independent days are they worth?||200 · 0.4 / 1.6 = 50.]]
[[ex:By which factor is the honest interval of the mean wider in this case?||The square root of 200 / 50, so 2.]]
[[ex:Ice cream sales and drowning rise together from April to July. How would you begin to examine this?||Both follow the summer. Compare the changes from day to day, or days with the same temperature.]]''',
discover=r'''
<h2>The question</h2>
<p>A farmer tries a new fertiliser. He puts it on the left half of the field and nothing on the right. Afterwards the left half carries more, and the test says: certain. In truth the fertiliser does nothing at all. How often does this happen, and how should he have done it?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Three kinds of ground:</b> without patches, with small ones, with large ones.</li><li><b>Two plans:</b> half and half, or every second square like on a chessboard.</li><li><b>Guess:</b> how often does the test raise a false alarm?</li></ol>
[[code:s12_3||A field in patches]]
<h2>Read the result carefully</h2>
<p>Without patches both plans keep their promise. With small patches, half and half raises a false alarm in <b>54%</b> of the cases, with large ones in <b>75%</b>. The chessboard stays below 8%. If the patches are large, it even never raises one, because each square is compared with a neighbour of the same kind. Then the test is too careful.</p>
<p>The last line shows how to examine a single field: shuffle the squares 999 times. The likeness of real neighbours was 0.66, the largest one by chance was 0.10. This number is called <b>Moran’s I</b>.</p>
<h2>Try to break it</h2>
<ul><li>Draw the squares for the fertiliser by lot. Is this as good as the chessboard?</li><li>Let the ground become better evenly from left to right. Which plan survives?</li></ul>
<h2>Limits</h2>
<ul><li>In real fields the fertiliser runs over to the neighbour. Then a chessboard is a bad idea, and one needs strips in between.</li><li>Our formula for the worth of n years holds only if the likeness fades evenly. For the Nile, that is doubtful.</li><li>That something changed around 1898 is visible. Why it did, is not in the table.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Write down your mood from 1 to 10 for four weeks. How alike are neighbouring days?</li><li>Look for two curves on the internet that “prove” something together. Draw the changes from year to year.</li><li>You want to know how loud your town is. Where, and how often, do you measure?</li></ol>''',
papers=["yule1926","granger1974","moran1950"],film=F("The river remembers"),quiz="")

L["r9"]=dict(
lead="One cannot give people dirty water by lot. But sometimes the world has done something that is nearly as good, and one only has to notice it.",
data=[],
understand=r'''
<h2>Two pipes in one street</h2>
<p>London, 1854. Cholera is killing thousands. Most doctors believe that it comes from bad air. The doctor John Snow believes that it comes from the water.</p>
<p>In the south of the city, two companies sell water, and their pipes run <b>through the same streets</b>. One house has this one, the next house the other. The company Southwark and Vauxhall takes its water from the Thames in the middle of the town, where the sewage flows in. The company Lambeth has moved its pump up the river two years before, to clean water.</p>
<p>Rich and poor, old and young, the same air, the same street. Nobody had chosen his company because of the cholera, most did not even know its name. Snow saw it at once: no experiment could have been planned better. He went from door to door.</p>
<p>For each 10,000 houses with the dirty water, there were <b>315 deaths</b> in seven weeks. With the clean water, <b>38</b>.</p>
<h2>Where chance has a hand</h2>
<p>This is called a <b>natural experiment</b>. One looks for a place where something decides that has <b>nothing else to do with the result</b>.</p>
<ul><li><b>A border.</b> From 60 points on, there is a scholarship. Who has 60 and who has 59 is almost chance. So compare just these. This is called <b>regression discontinuity</b>.</li><li><b>A push.</b> A lot decides who gets an invitation. Not all obey, but the lot pushes some of them. This is called an <b>instrument</b>.</li></ul>
[[sim:threshold]]
<h2>Three things people get wrong</h2>
[[mis:Then one compares all above the line with all below it.||Only those close to it. Somebody with 95 points is not the twin of somebody with 20.
Any accident will do.||It must not reach the result in any other way. This cannot be proved with the data, one has to argue for it.
The result holds for everybody.||It holds for people at the border, or for those whom the push has moved. For others it may be different.]]''',
master=r'''
<h2>Snow’s table</h2>
[[code:r9_1||London, 1854]]
<p>The dirty water brought <b>8.4 times</b> as many deaths. In many books you will find 37 and 59 deaths for each 10,000 houses in the last two lines, as Snow printed them. From his own counts one gets 38 and 55. It changes nothing in the story, but it shows why one calculates again.</p>
<h2>A push that not everybody follows</h2>
[[eq:\text{effect}=\frac{E[y\mid\text{letter}]-E[y\mid\text{no letter}]}{P(\text{course}\mid\text{letter})-P(\text{course}\mid\text{no letter})}||How much the letter changes the result, divided by how many people it moves into the course.]]
[[code:r9_2||A letter, and those who obey]]
<p>Whoever took the course is 11.9 points better. But those with zeal went more often, and they would have been better anyway. The letter came by lot. It moves 30% of the people and raises the result by 1.53. So for those whom it moved, the course brings <b>5.1</b>. The truth is 5.</p>
<p>The lower table shows the price. If only 3% obey the letter, half of all studies find something outside 0 to 16.5. One divides by a small number, and then every bit of luck becomes huge. This is called a <b>weak instrument</b>.</p>
<h2>What you must believe</h2>
<ul><li><b>The push is like a lot.</b> It does not know whom it meets.</li><li><b>It works only through the treatment.</b> If the letter itself gives courage, the calculation is wrong.</li><li><b>Nobody does the opposite</b> out of defiance.</li><li><b>At a border:</b> nobody can steer exactly on which side he lands.</li></ul>
<h2>Exercises</h2>
[[ex:The letter raises the result by 2 points and moves a quarter of the people into the course. What does the course bring for them?||2 / 0.25 = 8 points.]]
[[ex:Just below a border the line ends at 48, just above it begins at 53. How large is the effect?||5, for people at the border.]]
[[ex:“Distance to the next hospital” is to be the push for “was treated there”. What could go wrong?||People far away live in the country, and are older and poorer. Then the distance reaches the result in other ways, too.]]''',
discover=r'''
<h2>The question</h2>
<p>From 60 points on there is a scholarship. In truth it brings 3. Good students do better anyway, and not even in a straight line. How far from the border may one look? And what happens if somebody has helped a little with the marks?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Near or far?</b> Near the line people are alike, but there are few of them.</li><li><b>What gives cheating away?</b> Think about it before you read on: what would one have to count?</li></ol>
[[code:r9_3||At the line]]
<h2>Read the result carefully</h2>
<p>All against all, the scholarship seems to bring 13.2. With a wide window the lines cannot follow the bend, and one finds 4.2 with an uncertainty of only 0.2. This is the most dangerous answer: <b>exact and wrong</b>. With 5 points to the left and right it is 3.1, with 2 points 2.9, but the uncertainty has grown to 0.9.</p>
<p>In the second case kind teachers have lifted keen pupils over the line. The jump doubles to 5.9. Nothing in the line itself tells you so. But <b>count the people</b>: just below there are 96, just above 382. In a fair world there would be about the same number on both sides. In 2008 Justin McCrary made a test of this idea.</p>
<h2>Try to break it</h2>
<ul><li>Let the teachers lift pupils by lot and not the keen ones. Is the jump still wrong?</li><li>Move the line in the calculation to 50, where nothing happens. Do you find a jump there?</li></ul>
<h2>Limits</h2>
<ul><li>Snow’s table counts houses and not people. How many lived in each, he did not know for this comparison.</li><li>A result at 60 points says nothing about pupils with 30.</li><li>In real studies, one shows the result for several windows and not only for the most beautiful one.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Look for three borders in your life: an age, a mark, a postcode. For what question would each be a natural experiment?</li><li>Somebody wants to use the weather as a push. For which question could that work, for which not?</li><li>Read about the draft lottery of the Vietnam war. What was drawn there, and what did researchers find out with it?</li></ol>''',
papers=["thistlethwaite1960","angrist1996","mccrary2008"],film=F("Two pipes in one street"),quiz="")

L["d6"]=dict(
lead="There are a thousand lines between two groups. One of them stays as far away from everybody as possible.",
data=[],
understand=r'''
<h2>The widest street</h2>
<p>Two villages quarrel. A border is needed, and everybody wants it as far away from his own house as possible. There are countless lines that separate the two villages. Which one is the fairest?</p>
<p>Do not draw a line. Build a <b>street</b>. Make it wider and wider, until it touches houses on both sides. Turn it until it can become wider still. In the end there is <b>one</b> widest street. The border runs down its middle.</p>
<h2>Only the houses at the kerb count</h2>
<p>Something is strange about this street. Pull down all the houses that do not stand directly at the kerb. The street stays exactly where it is. Only three or four houses hold it. They are called <b>support vectors</b>, and they have given the method its name: support vector machine.</p>
<p>And why wide? Because new houses will be built. If one of them stands a little nearer to the border than the old ones, a wide street still puts it on the right side.</p>
<h2>And if no street is possible?</h2>
<p>One village lies in the middle, the other one in a ring around it. No straight street in the world separates them. Now comes the trick: <b>lift the ground</b>. Let the land rise, the further out, the higher. The ring now stands on the mountain, the village lies in the valley. A flat sheet of glass at half the height separates them.</p>
[[sim:widest]]
<h2>Three things people get wrong</h2>
[[mis:The method looks at all points.||At all of them while learning. Afterwards most of them could be thrown away.
A border that makes no mistakes is the best one.||With points felt closely enough, there is always one. It learns by heart.
One really has to calculate the height.||No. It is enough to know how alike two points are. This is what saves the work.]]''',
master=r'''
<h2>As wide as possible</h2>
[[eq:\min_{w,b}\ \tfrac12\|w\|^2\quad\text{so that}\quad y_i\,(w\cdot x_i+b)\ge1\ \text{ for all }i||The street is 2 divided by the length of w. So a short w means a wide street. The condition: every point stands on its own side, and not on the street.]]
[[code:d6_1||The widest street]]
<p>Of 60 points, three stand at the kerb. With these three alone one finds the same street, 1.069 wide. And because one should not believe a method only because it is famous, the last line tries 1,801 directions one by one. None is better.</p>
<h2>Only likeness counts</h2>
<p>The whole calculation needs nothing but products of two points. If one replaces this product by another measure of likeness, the method works in a lifted world that nobody has to build.</p>
[[eq:k(a,b)=\exp\!\Big(-\frac{\|a-b\|^2}{2\gamma^2}\Big)||Likeness: 1 for the same place, nearly 0 far away. Gamma says how far a point is felt. This is called a kernel.]]
[[code:d6_2||Lifting, without lifting]]
<p>Flat, one gets 66% right. With the height x² + y² it is 100%. With likeness alone also 100%, and only 11 of 120 points decide. The last line shows why this works: to lift and then multiply gives 25. To multiply and then square gives 25 as well, with much less work.</p>
<h2>What you must believe</h2>
<ul><li><b>All columns have the same scale.</b> The width of a street in kilometres and years means nothing.</li><li><b>The likeness fits the matter.</b> Whether two texts or two molecules are alike is a question for people who know about them.</li><li><b>There are not too many cases.</b> Each one is compared with each. With a million it becomes slow.</li></ul>
<h2>Exercises</h2>
[[ex:w = (3, 4). How wide is the street?||The length of w is 5, so 2 / 5 = 0.4.]]
[[ex:Points at 1, 2, 3 are red, points at 7, 8 are blue. Where does the border run, how wide is the street, and which points decide?||At 5, the street is 4 wide, from 3 to 7. These two decide.]]
[[ex:You add a hundred red points far away from the street. What happens to the border?||Nothing.]]''',
discover=r'''
<h2>The question</h2>
<p>Real groups overlap. Then one has to allow mistakes, and say what one costs. And one has to say how far a point is felt. Two knobs. What happens if one turns them?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The data:</b> two moons that reach into each other, 150 points for learning, 4,000 new ones for checking.</li><li><b>Guess:</b> with which setting is everything right that was learned? And is this the best one?</li></ol>
[[code:d6_3||Two knobs]]
<h2>Read the result carefully</h2>
<p>Read the first five lines from top to bottom. The less far a point is felt, the more is right among the learned ones: 83, 89, 93, 97, 99%. But the new ones first rise to 96%, then fall to 92%, and at the end to <b>67%</b>. Then each point is an island, and whoever lands between the islands gets an answer by chance.</p>
<p>The last three lines turn the price of a mistake. Too cheap: the border does not take the trouble to bend. Too expensive: it bends for each single stray point. In between lies the best place, and it can only be found <b>with points that were not learned</b>.</p>
<p>Look at the last column, too. If nearly all points decide, something is wrong: either everything is learned by heart, or nothing is.</p>
<h2>Try to break it</h2>
<ul><li>Multiply one of the two columns by 100. What becomes of the 96%?</li><li>Let 10% of the learned points carry the wrong colour. Which price is the best one now?</li></ul>
<h2>Limits</h2>
<ul><li>We have looked at the new points for each setting. The best number of the table is therefore a little too good. In practice one takes a cross-validation, and keeps a last set.</li><li>The method says on which side a point lies, but not how certain it is.</li><li>Around 2000 this was the best that one knew for many tasks. For pictures and speech, networks have overtaken it since. For small tables it is still a good choice.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Draw two groups of points on paper and look for the widest street with a ruler. Which points hold it?</li><li>Where in daily life does only the borderline case count, and not the many clear ones?</li><li>How would you say how alike two songs are, with a single number?</li></ol>''',
papers=["boser1992","cortes1995","fernandez2014"],film=F("The widest street"),quiz="")

L["d8"]=dict(
lead="A hundred columns may be the shadow of three things that nobody has measured. If one finds the right side to look from, one can see them.",
data=["wines.csv"],
understand=r'''
<h2>Shadows on the wall</h2>
<p>Hold a bicycle into the light. From the front its shadow is a thin line. From the side it is a bicycle. It is the same thing, and the shadow has two dimensions both times. But one of them shows nearly everything and the other nearly nothing.</p>
<p>Data have more than three dimensions. A table with 13 columns is a cloud in a space with 13 directions. Nobody can see it. But one can <b>turn it</b> and look at its shadow. And one can calculate from which side the shadow is widest. This is called <b>principal component analysis</b>.</p>
<h2>What thirteen columns had in common</h2>
<p>In Italy, somebody measured 13 things in each of 178 wines: alcohol, colour, acids, and so on. The calculation gets this table and nothing else. It turns the cloud and shows its widest shadow. In it lie <b>three heaps</b>.</p>
<p>The wines had been made from three kinds of grapes. Nobody had told the calculation.</p>
[[sim:shadow]]
<h2>If the paper is rolled up</h2>
<p>A sheet of paper is flat. Roll it up, and no straight shadow in the world will show you what is written on it. All of them put layers on top of each other. Then one must not look through the air. One has to <b>walk along the paper</b>, from neighbour to neighbour.</p>
<h2>Three things people get wrong</h2>
[[mis:The first shadow shows the most important thing.||The widest thing. If one column is measured in millimetres and another in kilometres, the millimetres win.
What is left out was noise.||Perhaps just the small direction mattered to you.
Two heaps in the picture are two kinds.||Sometimes. Some methods make heaps out of plain chance. Ask again, in new data.]]''',
master=r'''
<h2>The widest side</h2>
[[eq:S\,w_k=\lambda_k\,w_k,\qquad\text{share}_k=\frac{\lambda_k}{\lambda_1+\dots+\lambda_p}||S is the table of variances and covariances. Its eigenvectors are the directions, and its eigenvalues say how wide the cloud is there.]]
[[code:d8_1||178 wines]]
<p>The first two shadows keep <b>55%</b> of what makes the wines differ. That does not sound like much. But if one gives each wine to the nearest of three centres in this picture, it is right for <b>173 of 178</b>.</p>
<h2>Which unit? How many shadows?</h2>
[[code:d8_2||Units, and luck]]
<p>In the original units, the first shadow keeps 99.8%. A dream! But it is only a picture of one column: proline, which happens to have the largest numbers. Write proline in grams and ash in milligrams, and all of a sudden it is ash. So first bring all columns to the same scale.</p>
<p>And how many shadows does one keep? Shuffle each column on its own. Then nothing belongs together any more, and what still looks like a direction is luck. The first three are wider than luck, the fourth is not.</p>
<h2>What you must believe</h2>
<ul><li><b>Straight directions are enough.</b></li><li><b>What varies a lot is what matters.</b> The method does not know your question.</li><li><b>A few wild values do not decide.</b> They pull the direction towards themselves.</li></ul>
<h2>Exercises</h2>
[[ex:The variances along the new directions are 6, 3, 0.5 and 0.5. How much do the first two keep?||9 of 10, so 90%.]]
[[ex:Two columns, brought to the same scale, have a correlation of 0.6. How much does the first direction keep?||The eigenvalues are 1.6 and 0.4. So 80%.]]
[[ex:Two columns are nearly the same. What does this mean for the last eigenvalue?||It is nearly zero. One of the directions carries nothing new.]]''',
discover=r'''
<h2>The question</h2>
<p>We take a sheet of paper, throw 400 points onto it and roll it up. In space, each point has three numbers. In truth there are only two: how far along the sheet, and how high. Can one get them back?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>First</b> the straight shadows. How well do they agree with the length of the sheet?</li><li><b>Then</b> walk: join each point with its nearest neighbours, and measure distances only along these joints.</li><li><b>Guess:</b> how many neighbours should one take, few or many?</li></ol>
[[code:d8_3||The rolled sheet]]
<h2>Read the result carefully</h2>
<p>The two best straight shadows keep 74% of the spread, and still show nothing: the agreement with the length of the sheet is 0.21. With six neighbours for each point it is <b>1.00</b>. The sheet lies flat before us, although nobody has told the calculation that there was one. This method was published in 2000 and is called Isomap.</p>
<p>But look at the next line. With eight neighbours it is 0.76, with twelve only 0.20. A <b>single</b> joint through the air from one layer to the next is a short cut, and all long ways now run through it. One small choice decides between perfect and worthless. And in real data nobody knows the true length.</p>
<h2>Try to break it</h2>
<ul><li>Take 1,000 points instead of 400. May one now have twelve neighbours?</li><li>Take only four neighbours. What happens if the sheet falls into two pieces?</li></ul>
<h2>Limits</h2>
<ul><li>All 178 wines come from one region of Italy. Whether the heaps would also appear with other years and places is not in the table.</li><li>The three centres were calculated with the known kinds. So 173 of 178 is a little too friendly.</li><li>Popular methods such as t-SNE and UMAP draw beautiful heaps. The distances between them mean little.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Hold a fork, a cup and a chair into the light. How many shadows do you need in order to know what it is?</li><li>Think of ten questions about your friends. Which two or three things would be behind the answers?</li><li>Look for a picture with coloured heaps in an article. Does it say with which settings it was made, and whether others were tried?</li></ol>''',
papers=["pearson1901","jolliffe2016","tenenbaum2000"],film=F("Shadows on the wall"),quiz="")
