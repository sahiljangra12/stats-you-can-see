import html
esc=lambda s:html.escape(s,quote=True)
PY1='''import pandas as pd

people = pd.read_csv("vietnam_health.csv")
print(len(people), "people")
people.head()'''
PY2='''import pandas as pd
people = pd.read_csv("vietnam_health.csv")

truth = people["ill_days"].mean()
one_sample = people["ill_days"].sample(100).mean()

print("Truth:    ", round(truth, 2), "days")
print("One sample:", round(one_sample, 2), "days")'''
PY3='''import pandas as pd
import matplotlib.pyplot as plt
people = pd.read_csv("vietnam_health.csv")
truth = people["ill_days"].mean()

samples = []
for i in range(1000):
    samples.append(people["ill_days"].sample(100).mean())

plt.hist(samples, bins=30, color="#ffb347", edgecolor="white")
plt.axvline(truth, color="#0b7d58", linewidth=3)
plt.xlabel("Average days of illness in a sample of 100")
plt.title("1,000 random samples pile up around the truth")
plt.show()'''
PY4='''import pandas as pd
people = pd.read_csv("vietnam_health.csv")

at_pharmacy = people[people["pharmacy_visits"] > 0]

print("Truth:           ", round(people["ill_days"].mean(), 2))
print("Pharmacy only:   ", round(at_pharmacy["ill_days"].mean(), 2))
print("Size of bad sample:", len(at_pharmacy))'''
PY5='''import pandas as pd
people = pd.read_csv("vietnam_health.csv")

sample = people.sample(200)
share = 
print(share)'''
PY5S='''import pandas as pd
people = pd.read_csv("vietnam_health.csv")

sample = people.sample(200)
share = (sample["insured"] == "yes").mean()
print(share)'''
R1='''diamonds <- read.csv("diamonds.csv")
nrow(diamonds)
head(diamonds)'''
R2='''diamonds <- read.csv("diamonds.csv")

truth <- mean(diamonds$price)
one_sample <- mean(sample(diamonds$price, 100))

round(c(truth = truth, one_sample = one_sample))'''
R3='''diamonds <- read.csv("diamonds.csv")

samples <- replicate(1000, mean(sample(diamonds$price, 100)))

hist(samples, breaks = 30, col = "#ffb347", border = "white",
     main = "1,000 random samples pile up around the truth",
     xlab = "Average price in a sample of 100 (dollars)")
abline(v = mean(diamonds$price), col = "#0b7d58", lwd = 3)'''
R4='''diamonds <- read.csv("diamonds.csv")

first_rows <- diamonds$price[1:1000]

round(c(truth = mean(diamonds$price), first_1000 = mean(first_rows)))
range(first_rows)      # why is it wrong? look at the prices'''
R5='''diamonds <- read.csv("diamonds.csv")

sample <- diamonds[sample(nrow(diamonds), 200), ]
share <- 
share'''
R5S='''diamonds <- read.csv("diamonds.csv")

sample <- diamonds[sample(nrow(diamonds), 200), ]
share <- mean(sample$cut == "Ideal")
share'''
QUIZ=[
("A factory makes 80,000 batteries a day. It tests 50 of them until they die. What is the population?",["The 50 tested batteries","All 80,000 batteries made that day","All batteries in the world","The factory"],1,"The population is everything you want to know about. The 50 are the sample."),
("Why does the factory not test all of them?",["Testing would be too accurate","A sample is always better","Testing destroys the battery","80,000 is not a large number"],2,"A tested battery is an empty battery. Check them all and there is nothing left to sell."),
("What does “random sample” mean?",["Picking without thinking","Every member has a known, fair chance of being picked","Picking the first ones you meet","Picking people who look different"],1,"In the simplest kind, every member has the same chance. People who pick “without thinking” still pick what is near, new or easy."),
("Your 30 matches average 3.70 goals. The truth is 2.94. The matches were picked at random. What happened?",["Bias","A mistake in the formula","Ordinary luck of the draw","The sample was not a sample"],2,"Random samples miss a little, on both sides. With 30 matches, a miss this large is unusual but it happens."),
("You use 3,336 old matches and get 4.24 goals. You then add 1,000 more old matches. What happens to the error?",["It disappears","It stays, because the new matches come from the same old group","It halves","It becomes random"],1,"More of the same bad sample gives the same wrong answer. Only fair picking removes bias."),
("A school asks “How do you feel about homework?” on its website. 900 of 1,000 answers are angry. What is the biggest problem?",["900 is too few","The website is slow","Only students who chose to answer are counted","The average was not calculated"],2,"People with strong feelings answer more often. The number is large, but nobody was picked at random."),
("Look at the letters. Which one can you calculate from your 30 matches?",["\\(\\mu\\)","\\(\\bar{x}\\)","Both","Neither"],1,"\\(\\bar{x}\\) is the average of your sample. \\(\\mu\\) belongs to the whole population, and you usually never see it."),
("A town of 50,000 and a country of 50 million each poll 1,000 people, picked at random. Which poll is more trustworthy?",["The town’s, by far","The country’s, by far","They are about equally good","It cannot be known"],2,"The size of the sample and how it was picked matter. The size of the population hardly does, as long as the sample is a small part of it."),
]
def EP1(page,lab,film,rail,scripts,head):
    items=[("watch","Watch"),("understand","Understand"),("formula","Formula"),("ask","Ask"),("research","Research"),("code","Code"),("check","Check yourself")]
    J=lambda q,a,why:f'<div class="q" data-a="{a}" data-why="{esc(why)}"><p>{q}</p><div class="seg"><button data-v="yes" aria-pressed="false">It can</button><button data-v="no" aria-pressed="false">It can’t</button></div><p class="why" role="status" hidden></p></div>'
    quiz="".join(f'<fieldset data-a="{a}" data-why="{esc(w)}"><legend>{i+1}. {q}</legend>'+"".join(f'<label><input type="radio" name="q{i}" value="{j}"><span>{o}</span></label>' for j,o in enumerate(os_))+'<p class="why" role="status" hidden></p></fieldset>' for i,(q,os_,a,w) in enumerate(QUIZ))
    b=f'''<div class="lesson" data-lesson="1"><nav class="rail" aria-label="Steps in this lesson">{rail(items)}</nav><div>
<header class="lhead"><p class="eyebrow">Episode 1</p><h1>Population and sample</h1><p class="lead">In 1936, a magazine asked 2.4 million people and still named the wrong president. This lesson shows why, and how a much smaller sample can do better.</p></header>
<section class="step" id="watch"><h2>Watch the film</h2>{film("../../assets/video/episode-1.mp4","../../assets/img/episode-1.jpg","../../assets/video/episode-1.vtt")}<p style="margin-top:18px">About four minutes. Captions are on the player. Below, you can test the same idea on real data.</p></section>
<section class="step" id="understand"><h2>Understand it</h2>
<p>There are only two words to learn.</p>
<div class="table" tabindex="0"><table><thead><tr><th>Word</th><th>In 1936</th><th>What it means</th></tr></thead><tbody><tr><td><b style="color:var(--truth)">Population</b></td><td>Every American voter</td><td>Everything you want to know about</td></tr><tr><td><b style="color:var(--sample)">Sample</b></td><td>The 2.4 million who replied</td><td>The part you actually look at</td></tr></tbody></table></div>
<h3>You already use samples</h3>
<div class="table" tabindex="0"><table><thead><tr><th>In daily life</th><th>The sample</th><th>The population</th><th>What could go wrong</th></tr></thead><tbody>
<tr><td>Blood test</td><td>One small tube</td><td>All your blood</td><td>Very little. Blood is mixed all day by the heart.</td></tr>
<tr><td>Restaurant reviews</td><td>People who wrote one</td><td>Everyone who ate there</td><td>People write when they are very happy or very angry.</td></tr>
<tr><td>Trying a shirt</td><td>Ten minutes in the shop</td><td>Years of wearing it</td><td>It hasn’t been washed yet.</td></tr>
<tr><td>First week in a new job</td><td>Five days</td><td>The whole job</td><td>The first week is not a normal week.</td></tr></tbody></table></div>
<p>The blood test works because blood is mixed. The others need care, because the sample was not picked at random.</p>
<h3>Take your own samples</h3>
<p>This is a whole population: 50,093 real football matches. Each dot is one match, coloured by its number of goals. Because we have all of them, we know the truth. In real life, you don’t.</p>
<div class="play dark" id="pot"><div class="ctl"><span class="seg" role="group" aria-label="Where to take the sample from"><button data-mode="all" aria-pressed="true">Random: any match</button><button data-mode="old" aria-pressed="false">Only before 1950</button><button data-mode="recent" aria-pressed="false">Only since 2020</button></span></div>
<canvas role="img" aria-label="All football matches as dots, and a chart of the averages of your samples" height="380"></canvas>
<div class="read"><div><b data-r="last">–</b><span>your last sample</span></div><div><b data-r="n">0</b><span>samples taken</span></div><div><b data-r="in">–</b><span>within half a goal of the truth</span></div></div>
<p class="say" role="status"></p>
<div class="ctl"><button class="btn light" data-take="1">Take one sample</button><button class="btn small ghost" data-take="100">Take 100</button><button class="btn small ghost" data-a="clear">Clear</button><label>Matches in a sample <input type="range" min="0" max="7" value="3" step="1" aria-valuetext="30 matches"> <b data-r="size">30</b></label></div></div>
<h3>Try these three things</h3><ol><li>Take 100 random samples. Where is the middle of the pile?</li><li>Move the slider to 300 and take 100 more. The pile gets narrower. Bigger samples miss by less.</li><li>Now choose <b>Only before 1950</b> and use a sample of 1,000. The pile is very narrow, and it is in the wrong place.</li></ol>
<div class="plain"><b>Keep this:</b> a sample can be wrong in two ways. <b>Luck</b> pushes it a little to either side, and a bigger sample helps. <b>Bias</b> pushes it to one side, and a bigger sample does not help at all.</div></section>
<section class="step" id="formula"><h2>Build the formula</h2>
<p>You have already done it by eye. Now we write it down, one small step at a time.</p>
<h3>1. The average of your sample</h3><div class="eq">$$\\bar{{x}}=\\frac{{x_1+x_2+\\cdots+x_n}}{{n}}=\\frac{{\\sum x_i}}{{n}}$$</div>
<p class="plain"><b>In plain words:</b> add up everything in your sample, then divide by how many there are. \\(\\bar{{x}}\\) is said “x bar”. \\(n\\) is the number of things in the sample. \\(\\sum\\) just means “add them all up”.</p>
<p>For example, one random sample of 30 matches had 111 goals:</p><div class="eq">$$\\bar{{x}}=\\frac{{111}}{{30}}=3.70$$</div>
<h3>2. The average of the whole population</h3><div class="eq">$$\\mu=\\frac{{\\sum x_i}}{{N}}$$</div>
<p class="plain"><b>In plain words:</b> the same sum, but over everything. \\(\\mu\\) is a Greek letter, said “mew”. Capital \\(N\\) is the size of the whole population. We almost never know \\(\\mu\\), so we use \\(\\bar{{x}}\\) to guess it.</p>
<h3>3. What can go wrong, in one line</h3><div class="eq">$$\\underbrace{{\\bar{{x}}-\\mu}}_{{\\text{{your error}}}}=\\text{{bias}}+\\text{{luck}}$$</div>
<p class="plain"><b>In plain words:</b> how far you missed is made of two parts. Picking at random removes the bias. A bigger sample shrinks the luck. Episode 12 shows exactly how fast it shrinks.</p>
<h3>4. Why is a random sample a fair guess?</h3><p>Here is a tiny population: four numbers. We take <b>every possible sample of two</b>. Change the numbers to anything you like.</p>
<div class="play" id="tiny"><div class="nums">{"".join(f'<input type="text" inputmode="decimal" value="{v}" aria-label="Number {i+1} in the population">' for i,v in enumerate((2,4,6,12)))}<button class="btn small ghost" data-a="rand">Surprise me</button></div><div class="pairs" aria-live="off"></div><p class="say" role="status"></p></div>
<p>Blue samples came out too low. Red samples came out too high. Together they balance perfectly. That is not a lucky example, and here is why.</p>
<ol><li>Call the four numbers \\(a, b, c, d\\). There are 6 possible pairs.</li><li>Each number appears in exactly 3 of the 6 pairs, once with each partner.</li><li>So if we add up all six averages, every number is counted 3 times, and halved each time:</li></ol>
<div class="eq">$$\\begin{{aligned}}&\\tfrac{{1}}{{6}}\\left(\\tfrac{{a+b}}{{2}}+\\tfrac{{a+c}}{{2}}+\\cdots+\\tfrac{{c+d}}{{2}}\\right)\\\\[6pt]=\\;&\\tfrac{{1}}{{6}}\\cdot\\tfrac{{3(a+b+c+d)}}{{2}}\\\\[6pt]=\\;&\\tfrac{{a+b+c+d}}{{4}}=\\mu\\end{{aligned}}$$</div>
<p class="plain"><b>In plain words:</b> nobody is counted more than anybody else. When everyone gets the same chance, the average of all possible samples is exactly the truth. Statisticians write this as \\(E[\\bar{{x}}]=\\mu\\), and call it <b>unbiased</b>.</p></section>
<section class="step" id="ask"><h2>Ask a good question</h2>
<p>Data does not speak first. You ask, and it answers only what you asked. A good question to a dataset has five parts.</p>
<div class="table" tabindex="0"><table><thead><tr><th>Part</th><th>Ask yourself</th><th>Example</th></tr></thead><tbody>
<tr><td><b>Who</b></td><td>What is the whole population?</td><td>All countries and territories in 2022</td></tr><tr><td><b>What</b></td><td>What exactly do we measure, in which unit?</td><td>CO₂ per person, in tonnes</td></tr><tr><td><b>Compared with what</b></td><td>Which groups, or which year?</td><td>Rich and poor countries</td></tr><tr><td><b>Who is missing</b></td><td>What is not in the table, and why?</td><td>54 places with no income figure</td></tr><tr><td><b>What would change my mind</b></td><td>Which result would prove me wrong?</td><td>Poor countries emitting as much as rich ones</td></tr></tbody></table></div>
<h3>From weak to strong</h3><div class="table" tabindex="0"><table><thead><tr><th>Weak question</th><th>Why it is weak</th><th>Strong question</th></tr></thead><tbody>
<tr><td>Is pollution bad?</td><td>A table can’t decide what is bad</td><td>How many tonnes of CO₂ per person did the average country emit in 2022?</td></tr>
<tr><td>Do rich countries pollute?</td><td>“Rich” and “pollute” are not defined</td><td>Did countries with more than $30,000 per person emit more CO₂ per person than the others?</td></tr>
<tr><td>What will fix the climate?</td><td>It needs causes; this is one year of facts</td><td>Among countries with similar income, do those with more renewable electricity emit less?</td></tr></tbody></table></div>
<h3>Can this data answer it?</h3><p>The table for the next step has one row for each of 218 countries and territories, in 2022. Its columns are population, income, energy use, renewable electricity and CO₂.</p>
<div class="judge">{J("Which countries emitted the most CO₂ per person in 2022?","yes","There is one row per country and a column for exactly this.")}{J("Do richer people inside India emit more than poorer people?","no","One row is a whole country. The table knows nothing about differences inside it.")}{J("Did emissions fall after 2015?","no","Only one year is in the table. A change over time needs at least two.")}{J("Do countries with more income tend to use more energy?","yes","Both columns are there, so you can see if they move together. It still can’t tell you that one causes the other.")}</div>
<h3>One more trap: the average of what?</h3><p>In this table, one row is one <b>country</b>. So Tuvalu counts as much as India. The average <b>country</b> emitted 4.59 tonnes per person, but the middle country only 3.18. Neither one is “the average person on Earth”. Always say what one row is.</p></section>
<section class="step" id="research"><h2>Do real research</h2>
<p><b>Our question:</b> on average, how much CO₂ did a country emit per person in 2022? <b>Our problem:</b> imagine we can only afford to study 30 countries. Which 30 should we visit?</p>
<div class="play" id="study"><div class="seg" role="group" aria-label="How to choose 30 countries"><button data-s="random" aria-pressed="false">30 at random</button><button data-s="rich" aria-pressed="false">30 richest</button><button data-s="poor" aria-pressed="false">30 poorest</button><button data-s="big" aria-pressed="false">30 with most people</button></div><p class="say" role="status">Choose a way to pick 30 countries. Bigger circles have more people. Touch one to see its name.</p><canvas role="img" aria-label="Chart of income and CO₂ per person for each country, with your 30 chosen countries highlighted" height="440"></canvas><p style="font-size:.92rem;color:var(--soft);margin:10px 0 0">54 places have no income figure, so they have no circle here. They can still be picked at random and they are counted in the truth.</p></div>
<h3>What a careful researcher writes down</h3><ol><li><b>Population:</b> 218 countries and territories with a CO₂ figure for 2022.</li><li><b>Sample:</b> 30, picked at random by computer.</li><li><b>Result:</b> the average in the sample, next to its number of countries.</li><li><b>Who is missing:</b> places with no CO₂ record. For income, 54 places are missing, and most are small islands. Their average CO₂ is 5.07, while the others average 4.43.</li><li><b>What we do not claim:</b> we did not show that income causes emissions. We only saw them move together.</li></ol>
<p>With 30 random countries, about 95 of 100 samples land between 3.0 and 6.5. That is wide. Countries differ a lot, so 30 is a small sample here. An honest answer says so.</p></section>
<section class="step" id="code"><h2>Do it in code</h2><p>The same idea in three tools, each with a different dataset. Choose one, or try all three. New to coding? Start with the <a href="../../learn/python/index.html">Python</a>, <a href="../../learn/r/index.html">R</a> or <a href="../../learn/excel/index.html">Excel</a> course.</p>
<div class="tabs" role="tablist" aria-label="Choose a tool"><button role="tab" id="t-py" aria-controls="p-py" aria-selected="true">Python</button><button role="tab" id="t-r" aria-controls="p-r" aria-selected="false">R</button><button role="tab" id="t-xl" aria-controls="p-xl" aria-selected="false">Excel</button></div>
<div id="p-py" role="tabpanel" aria-labelledby="t-py"><p><b>Health.</b> In 1997, a survey asked 27,765 people in Vietnam about illness, medicine and insurance. We treat these people as our whole population. The question: how many days of illness did a person report, on average?</p>
<h3>1. Open the data</h3><p>One row is one person.</p>{lab("python",PY1,"episode-1/vietnam_health.csv")}<h3>2. Truth and one sample</h3><p>Run it several times. The sample changes. The truth doesn’t.</p>{lab("python",PY2,"episode-1/vietnam_health.csv")}<h3>3. A thousand samples</h3>{lab("python",PY3,"episode-1/vietnam_health.csv")}<h3>4. A bad sample</h3><p>Suppose we only ask people we meet at the pharmacy. There are over 7,000 of them.</p>{lab("python",PY4,"episode-1/vietnam_health.csv")}<p>More than double the truth. People at a pharmacy are there because they are ill. Doctors call this a clinic sample.</p>
<h3>Your turn</h3><p class="task">Take 200 random people and find the share who have health insurance. Store it in <code>share</code>. The truth is about 0.16.</p>{lab("python",PY5,"episode-1/vietnam_health.csv","0.05 < share < 0.30",PY5S)}</div>
<div id="p-r" role="tabpanel" aria-labelledby="t-r" data-hide><p><b>Economics.</b> This table holds 53,940 diamonds with their price in dollars. The question: what does a diamond in this list cost, on average?</p>
<h3>1. Open the data</h3><p>One row is one diamond.</p>{lab("r",R1,"episode-1/diamonds.csv")}<h3>2. Truth and one sample</h3>{lab("r",R2,"episode-1/diamonds.csv")}<h3>3. A thousand samples</h3>{lab("r",R3,"episode-1/diamonds.csv")}<h3>4. A bad sample</h3><p>The lazy way: just take the first 1,000 rows. Many people do this at work.</p>{lab("r",R4,"episode-1/diamonds.csv")}<p>The list is partly sorted by price, so the first rows are not like the rest. The top of a file is never a random sample.</p>
<h3>Your turn</h3><p class="task">Take 200 random diamonds and find the share with an <code>Ideal</code> cut. Store it in <code>share</code>. The truth is about 0.40.</p>{lab("r",R5,"episode-1/diamonds.csv","share > 0.24 && share < 0.56",R5S)}</div>
<div id="p-xl" role="tabpanel" aria-labelledby="t-xl" data-hide><p><b>Finance.</b> This workbook lists 495 large US companies and their yearly revenue. The question: how much does a company in this list sell in a year, on average?</p><p><a class="btn" href="../../data/episode-1/episode-1-excel.xlsx" download>Download the workbook</a></p>
<ol><li><b>Open the sheet “Data”.</b> One row is one company. Revenue is in column C, in billions of dollars. Column E holds <code>=RAND()</code>, a random number for each company.</li><li><b>Find the truth.</b> In the sheet “Sample”, the truth is <code>=AVERAGE(Data!C2:C496)</code>. It is 37.3.</li><li><b>Take a random sample.</b> The 30 companies with the smallest random numbers are your sample: <code>=INDEX(Data!A$2:A$496, MATCH(SMALL(Data!E$2:E$496, 1), Data!E$2:E$496, 0))</code>. Press <b>F9</b> (on a Mac, <b>Fn + F9</b>) to draw again.</li><li><b>Take a bad sample.</b> The 30 biggest names, such as Amazon and Walmart, average 281. That is more than seven times the truth. Famous is not random.</li><li><b>Take 200 samples.</b> The sheet “Many samples” does it for you and draws the pile. Press F9 and watch it move.</li></ol>
<h3>Your turn</h3><p class="task">In the sheet “Your turn”, find the share of your 30 companies that made a loss. Then compare it with the truth. The answer is in the sheet “Answers”.</p><p>The pile leans to the right here, because a few giant companies pull the average. Episode 2 is about exactly this.</p></div></section>
<section class="step" id="check"><h2>Check yourself</h2><p>Eight questions. You can try as often as you like.</p><form class="quiz" onsubmit="return false">{quiz}</form><div class="row" style="margin-top:28px"><button class="btn" id="quizbtn">Check my answers</button><button class="btn ghost" id="quizreset">Start again</button></div><p class="lead" id="quizres" role="status" style="margin-top:18px;min-height:1.6em"></p>
<h3 style="margin-top:44px">Write one question of your own</h3><p>Think of something you want to know about your town, your work or your school. Write it so that data could answer it.</p><textarea class="own" aria-label="Your question"></textarea><ul class="checks"><li><label><input type="checkbox"> I say who or what the whole population is.</label></li><li><label><input type="checkbox"> I say what I would measure, and in which unit.</label></li><li><label><input type="checkbox"> Everyone has a fair chance to be picked.</label></li><li><label><input type="checkbox"> I can name one group that might be missing.</label></li></ul><p>It is saved only in this browser.</p>
<div class="plain" style="margin-top:36px"><b>The whole lesson in one line:</b> more data does not fix a bad sample.</div>
<div class="nextprev"><a class="btn ghost" href="../../index.html#episodes">All episodes</a><a class="btn" href="../../learn/python/index.html">Learn Python</a></div></section></div></div>'''
    page("episodes/1/index.html","Episode 1: Population and sample","How can 2.4 million answers be wrong? A documentary, 50,093 football matches to sample, real research, and code in Python, R and Excel.",b,"ep",scripts,head)
