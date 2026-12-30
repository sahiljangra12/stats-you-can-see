"""The first three finished lessons. Six more are in lessons2.py. Formulas are between $ signs. [[...]] blocks are filled in by build.py."""
L={}
L["m6"]=dict(
lead="Multiply an arrow by a matrix and it usually turns. A few directions only get longer or shorter. Find them and you know what happens after a thousand steps, without taking the thousand steps.",
data=["countries_2022.csv"],
understand='''
<h2>A question about bicycles</h2>
<p>A city has two bike stations, one at the park and one at the train station. Every day, 20% of the park’s bikes end up at the train station, and 10% of the station’s bikes end up at the park. On Monday all 90 bikes stand at the park. Where will they be next month?</p>
<p>You could follow the bikes day by day. After one day 72 are left at the park, after two days 59.4 on average, then 50.6. The numbers move less and less. They come to rest at 30 and 60.</p>
<p>Start with all the bikes at the station instead. They come to rest at 30 and 60 again. The starting point is forgotten. The split “one to two” belongs to the <b>rule</b>, not to the bikes. If today’s bikes are split one to two, tomorrow’s are too: 20% of 30 leave the park, 10% of 60 arrive, and both are 6.</p>
<h2>Arrows that do not turn</h2>
<p>Write the bikes as an arrow: so many to the right for the park, so many up for the station. The daily rule is a matrix. It takes today’s arrow and gives you tomorrow’s. Almost every arrow changes direction. The arrow (30, 60) does not.</p>
<p>A direction that a matrix leaves alone is called an <b>eigenvector</b>. The number that says how much it is stretched is its <b>eigenvalue</b>. For the bikes that number is 1, because no bike is lost.</p>
[[sim:eigen]]
<h2>Where you have already met them</h2>
<ul><li><b>A search engine</b> asks where a person who clicks links at random ends up. That is the bike question with billions of stations.</li><li><b>A bridge or a guitar string</b> has shapes in which it likes to swing. They are eigenvectors, and the eigenvalues give the pitch.</li><li><b>A table with many columns</b> often varies mostly along one hidden direction. Finding it is the job of principal component analysis, which you will do below with real countries.</li></ul>
<h2>Three things people get wrong</h2>
[[mis:Every matrix has such directions.||Not with ordinary numbers. A quarter turn moves every arrow. Try “rotate” in the experiment.
An eigenvector is one particular arrow.||It is a whole line. If (1, 2) works, so do (2, 4) and (−1, −2). Two programs may give you opposite signs, and both are right.
The largest eigenvalue is the most important one.||Only for the question “what wins if I repeat this many times?” In data it can simply mean that one column was measured in small units.]]''',
master='''
<h2>The definition</h2>
[[eq:A\\mathbf{v}=\\lambda\\mathbf{v},\\qquad \\mathbf{v}\\neq\\mathbf{0}||Applying the matrix does the same to this arrow as multiplying it by a plain number.]]
[[sym:A||a square matrix: the rule
\\mathbf{v}||the eigenvector: an arrow that keeps its line
\\lambda||the eigenvalue, “lambda”: how much the arrow is stretched. Negative means it is flipped
\\mathbf{0}||the arrow of length zero. It is excluded, because it would fit every rule and say nothing]]
<h2>Finding them by hand</h2>
<p>Bring everything to one side. The identity matrix $I$ changes nothing, so $\\lambda\\mathbf{v}=\\lambda I\\mathbf{v}$, and</p>
[[eq:(A-\\lambda I)\\,\\mathbf{v}=\\mathbf{0}||Some arrow that is not zero is squashed to nothing by the matrix A minus lambda.]]
<p>A matrix can only squash an arrow to nothing if it flattens the plane. Flattening means that areas become zero, and the determinant is exactly the factor by which areas grow. So the condition is $\\det(A-\\lambda I)=0$. For a 2 × 2 matrix with entries $a,b$ in the first row and $c,d$ in the second:</p>
[[eq:\\lambda^2-(a+d)\\,\\lambda+(ad-bc)=0||Square of lambda, minus the diagonal sum times lambda, plus the determinant, equals zero.]]
<p>The bikes have $a=0.8,\\;b=0.1,\\;c=0.2,\\;d=0.9$. The diagonal sum is 1.7 and the determinant is $0.72-0.02=0.70$. So</p>
[[eq:\\lambda^2-1.7\\lambda+0.7=(\\lambda-1)(\\lambda-0.7)=0||The two eigenvalues are 1 and 0.7.]]
<p>Put $\\lambda=1$ back: $0.8x+0.1y=x$ gives $y=2x$, the direction (1, 2). Put $\\lambda=0.7$ back: $0.8x+0.1y=0.7x$ gives $y=-x$, the direction (1, −1).</p>
<h2>Why this predicts the far future</h2>
<p>Split Monday’s arrow into the two directions that do not turn: $(90,0)=30\\,(1,2)+60\\,(1,-1)$. Each day the first part is multiplied by 1 and the second by 0.7. After $k$ days</p>
[[eq:\\text{park}_k=30\\cdot 1^k+60\\cdot 0.7^{\\,k}||Thirty bikes that stay for ever, plus a rest of sixty that shrinks by 30% every day.]]
<p>For $k=1$ this gives 72, as we counted. For $k=30$ the rest is about 0.001 of a bike. The second eigenvalue tells you <b>how fast</b> the start is forgotten.</p>
[[code:m6_1||From scratch, then with the library]]
<h2>The bridge to data</h2>
<p>Take a table, centre every column, and let $S$ be its covariance matrix. Project all rows onto one direction $\\mathbf{w}$ of length 1. The variance of the projected values is $\\mathbf{w}^\\top S\\,\\mathbf{w}$. Which direction keeps the most variance? Maximise it while the length stays 1:</p>
[[eq:\\frac{\\partial}{\\partial\\mathbf{w}}\\Big[\\mathbf{w}^\\top S\\mathbf{w}-\\lambda(\\mathbf{w}^\\top\\mathbf{w}-1)\\Big]=2S\\mathbf{w}-2\\lambda\\mathbf{w}=\\mathbf{0}\\;\\Longrightarrow\\;S\\mathbf{w}=\\lambda\\mathbf{w}||The best direction must be an eigenvector of the covariance matrix.]]
<p>Multiply from the left by $\\mathbf{w}^\\top$ and you see that the variance along it is $\\lambda$ itself. So the eigenvector with the largest eigenvalue is the first principal component. $S$ is symmetric, and symmetric matrices always have a full set of eigenvectors at right angles to each other.</p>
<h2>What it assumes, and when it fails</h2>
<ul><li>The matrix must be <b>square</b>. For other tables use the singular value decomposition.</li><li>Some matrices have <b>too few</b> directions. $\\begin{pmatrix}1&1\\\\0&1\\end{pmatrix}$ has only one.</li><li>If two eigenvalues are <b>nearly equal</b>, their directions are unstable. A little noise turns them by a lot, although the plane they span stays put.</li><li>The prediction “the largest one wins” needs a start that contains at least a bit of that direction, and a largest eigenvalue that is really larger than the others in size.</li></ul>
<h2>Exercises</h2>
[[ex:Find the eigenvalues of the matrix with rows (2, 1) and (1, 2), and the direction that belongs to each.||The diagonal sum is 4 and the determinant is 3, so λ² − 4λ + 3 = 0 and λ is 3 or 1. For 3 the direction is (1, 1), for 1 it is (1, −1). They are at right angles, as they must be for a symmetric matrix.]]
[[ex:A matrix has the eigenvalues 1 and 0.99. What does that tell you about the bikes?||They still settle, but very slowly. The rest shrinks by 1% a day, so after 30 days about 74% of it is still there. The final split is a poor forecast for next month.]]
[[ex:The matrix that turns every arrow by 90° has the rows (0, −1) and (1, 0). Calculate its eigenvalues and explain the result in one sentence.||λ² + 1 = 0 has no ordinary solution, only i and −i. No arrow keeps its line under a quarter turn, so there is no real eigenvector to find.]]''',
discover='''
<h2>The question</h2>
<p>Rich countries use more energy, and countries that use more energy emit more carbon dioxide. Are income, energy and emissions three facts about a country, or one fact measured three times?</p>
<p>The file has 218 countries and territories in 2022, collected by Our World in Data from the Global Carbon Project, the Energy Institute, Ember and the Maddison Project.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>Logs or not?</b> Income runs from hundreds to more than a hundred thousand. Without logs a few rich countries decide everything.</li><li><b>Standardise or not?</b> Kilowatt-hours have large numbers and tonnes have small ones. A covariance does not know that these are only units.</li><li><b>Who is missing?</b> 54 countries have no income value. They are not a random 54.</li></ol>
[[code:m6_2||One direction in three columns]]
<h2>Read the result carefully</h2>
<p>The first direction carries 96% of the variance, and all three columns enter it with nearly the same weight. Along this axis, countries really do look like one fact measured three times. The second direction sets income against energy and emissions: it separates countries that earn more than their energy use suggests from those that earn less. It is small, and for climate policy it is the interesting one.</p>
<p>What the result does <b>not</b> say: that income causes emissions, that the link must stay like this, or that it holds inside one country over time. It describes 164 countries in one year.</p>
<h2>Try to break it</h2>
[[code:m6_3||Bootstrap, and the analysis done carelessly]]
<p>The direction is stable. But look at the last line. With raw units the first component seems just as convincing, and carbon dioxide has vanished from it, only because tonnes are small numbers.</p>
<h2>Limits</h2>
<ul><li>Each country counts once, whether it has a million people or a billion.</li><li>Neighbours resemble each other, so 164 countries are fewer than 164 independent facts. The bootstrap interval is too narrow.</li><li>Emissions are counted where they arise, not where the goods are consumed.</li><li>High variance is not high importance. PCA knows nothing about your question.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Add the share of renewable electricity. Does it join the first direction or open a new one? Predict first.</li><li>Do the analysis for each continent. Where does the single direction break down?</li><li>In population genetics, the first two components of DNA data have drawn a map of Europe, and a later paper argued that such maps can be produced almost at will. Read both, then write one page: what would you check before you believe a PCA plot?</li></ol>''',
papers=["novembre2008","elhaik2022","turk1991"],
film=("The arrow that would not turn","6 to 7 minutes",[
("0:00","A square full of thin arrows, like grass seen from above. A slow push on one side, and the whole field shears. Every arrow turns. Two do not.","Push on the world, and almost everything in it turns. Almost."),
("0:40","A rental station at dawn. Ninety real-looking bikes at the park, none at the railway. Days pass by light and shadow only; the bikes drift across.","Nobody plans where the bikes go. And yet every month they end in the same place."),
("1:50","The same thirty days again, now from all bikes at the railway. The two histories run side by side and merge.","Two different beginnings. One ending. So the ending was never in the bikes."),
("2:40","The two piles become the two sides of one arrow. The daily rule becomes a push on the plane. The arrow swings, slower and slower, onto a line.","The rule has a favourite direction."),
("3:40","The formula appears next to the arrow, one sign at a time: first v, then A v on top of it, then lambda as the measured length.","A does to this arrow what a plain number would do."),
("4:40","A cloud of 164 countries turns in space until it is almost a line.","Three measurements. One direction."),
("5:50","Back to the field of arrows. The viewer now sees the two quiet ones at once.","Look for what does not turn."),
]),
quiz="Which arrows keep their line?")

L["r7"]=dict(
lead="Everyone learns to “control for” other factors. Sometimes that repairs a comparison. Sometimes it removes the very effect you are looking for, and sometimes it creates an effect that never existed. The numbers cannot tell you which. A drawing can.",
data=["births.csv"],
understand='''
<h2>The helicopter that seemed to kill</h2>
<p>Imagine a region where 1,500 injured people reach hospital, 500 by helicopter and 1,000 by road. Of the helicopter patients 24% die, of the others 7%. Should the helicopters be grounded?</p>
[[table:Invented numbers, to keep the arithmetic visible||Injury|By helicopter|Died|By road|Died||Severe|400|120 (30%)|100|40 (40%)||Mild|100|2 (2%)|900|27 (3%)||All|500|122 (24.4%)|1,000|67 (6.7%)]]
<p>Look at the rows. Among the severely injured the helicopter does better. Among the mildly injured it does better too. It looks deadly only because it is sent to the worst accidents. Severity decides <b>both</b> who flies and who dies. Here you must compare people with equally bad injuries.</p>
<h2>The babies that seemed to prove the opposite</h2>
<p>Now a real puzzle that kept researchers busy for decades. Babies of mothers who smoke are lighter and die more often. But look only at babies born very light, and those of smokers survive <b>more</b> often than those of non-smokers. Does smoking protect small babies?</p>
<p>No. Ask why a baby is very light. One reason is smoking. Others, such as serious birth defects, are far more dangerous. If a very light baby has a mother who smokes, smoking already explains the weight, and the dangerous reasons become less likely. By looking only at light babies you have tied together two causes that had nothing to do with each other.</p>
<p>In the first story, holding a third thing constant saved you. In the second it fooled you.</p>
<h2>Three shapes explain it all</h2>
<div class="shapes">[[dag:fork]][[dag:pipe]][[dag:collider]]</div>
[[sim:dag]]
<h2>Three things people get wrong</h2>
[[mis:The more variables I control for, the safer.||Holding a collider constant creates a false link, and holding a step in the middle constant hides part of the effect.
The data will show me which variables to include.||All three shapes can produce the same correlations. The choice needs knowledge about the world, not only a table.
If I drew the graph wrong, it was useless.||A wrong graph that others can see and attack is worth more than a hidden assumption nobody can find.]]''',
master='''
<h2>What the arrows mean</h2>
<p>A causal graph has a dot for each thing and an arrow from cause to effect. There may be no circles, because nothing can cause its own past. That is why it is called a directed acyclic graph, or DAG. The strongest statements are the arrows you <b>leave out</b>: a missing arrow claims that there is no direct effect at all.</p>
<h2>Open and closed paths</h2>
<p>A path is any route between two dots, whatever way the arrows point. Association flows along it if it is open.</p>
<ul><li>Through a <b>fork</b> $X\\leftarrow Z\\rightarrow Y$ or a <b>pipe</b> $X\\rightarrow Z\\rightarrow Y$ it flows, until you hold $Z$ constant.</li><li>Through a <b>collider</b> $X\\rightarrow Z\\leftarrow Y$ it does not flow, until you hold $Z$, or something caused by $Z$, constant.</li></ul>
<h2>The rule: close every back door</h2>
<p>A back door is a path from $X$ to $Y$ that begins with an arrow pointing <b>into</b> $X$. To estimate the total effect, choose a set of variables $Z$ so that every back door is closed, and that contains nothing caused by $X$. Then</p>
[[eq:P\\big(Y\\mid do(X=x)\\big)=\\sum_z P(Y\\mid X=x,\\,Z=z)\\;P(Z=z)||The chance of the outcome if we made everybody have x is the average over the groups z, each weighted by its size in the whole population.]]
[[sym:do(X=x)||we set X to x ourselves, as in an experiment. Different from only observing X = x
P(Y\\mid X=x,Z=z)||the chance of the outcome among people with this x in group z
P(Z=z)||how large group z is among everybody, not only among those with this x]]
<h2>The helicopter, corrected</h2>
<p>A third of all 1,500 patients are severely injured. So</p>
[[eq:P(\\text{dies}\\mid do(\\text{helicopter}))=0.30\\cdot\\tfrac13+0.02\\cdot\\tfrac23=0.113||If everyone flew, 11.3% would die.]]
[[eq:P(\\text{dies}\\mid do(\\text{road}))=0.40\\cdot\\tfrac13+0.03\\cdot\\tfrac23=0.153||If everyone went by road, 15.3% would die.]]
<p>The helicopter does not cost 17.7 points. It saves 4.0 points, provided that severity is the only common cause.</p>
<h2>How large is the bias?</h2>
<p>Let everything be linear with noise of variance 1, let $b$ be the true effect of $X$ on $Y$, let $a$ link $X$ and $Z$, and $c$ link $Z$ and $Y$. Then you can calculate what a regression finds in very large data.</p>
<p><b>Fork.</b> With $X=aZ+\\varepsilon_X$ and $Y=bX+cZ+\\varepsilon_Y$, the simple slope is the covariance of $X$ and $Y$ divided by the variance of $X$:</p>
[[eq:\\frac{\\operatorname{Cov}(X,Y)}{\\operatorname{Var}(X)}=\\frac{b(a^2+1)+ca}{a^2+1}=b+\\frac{ac}{1+a^2}||The true effect, plus the part that sneaks in through Z.]]
<p><b>Collider.</b> With $Y=bX+\\varepsilon_Y$ and $Z=aX+cY+\\varepsilon_Z$, the simple slope is right. Hold $Z$ constant and you get</p>
[[eq:\\frac{b-ac}{1+c^2}||The true effect minus what was let in, all shrunk. It can even change its sign.]]
<p>To see where this comes from: before you look at $Z$, your best guess for $Y$ is $bX$ with variance 1. Then $Z-aX=cY+\\varepsilon_Z$ is a second, noisy measurement of $Y$. Combining the two gives $\\big(bX+c(Z-aX)\\big)/(1+c^2)$, and the number in front of $X$ is the formula above.</p>
[[code:r7_1||The three shapes with a true effect of 0.5]]
<p>With $a=c=1$ and $b=0.5$ the formulas say 1.00 for the fork, 1.50 for the pipe and −0.25 for the collider. The simulation agrees.</p>
<h2>What you must believe</h2>
<ul><li><b>No open back door.</b> All common causes are measured and held constant. No test can prove this.</li><li><b>Overlap.</b> In every group there are people with and without the treatment. If all severe cases flew, there would be nothing to compare.</li><li><b>One treatment.</b> “Helicopter” means the same for everybody, and one person’s flight does not change another person’s chances.</li></ul>
<h2>Exercises</h2>
[[ex:A study asks whether a job training raises income. It holds constant whether people have a job today. Draw the graph. Is that a good idea?||No. Training → job → income: having a job is part of how the training works. Holding it constant removes that part. If ability also influences both getting a job and income, the job is a collider as well, and training becomes linked with low ability.]]
[[ex:Among the patients of a hospital, two diseases seem to exclude each other. In the whole town they are unrelated. What happened?||Each disease can bring you to the hospital, so “being in hospital” is a collider. If a patient does not have the first disease, something else brought them there, perhaps the second. This is known as Berkson’s bias.]]
[[ex:Severity in the helicopter example was judged by the crew after the flight. Why is that a problem?||The judgement may be influenced by the flight itself, for example because treatment on board improved the patient. Then severity is partly an effect of X. Use a value measured before the decision to fly.]]''',
discover='''
<h2>The question</h2>
<p>How much lighter are babies of mothers who smoke, and does it matter whether you take the length of the pregnancy into account? The file is a random sample of 1,000 births from the US birth records of 2014, prepared by OpenIntro.</p>
<h2>Draw first</h2>
<div class="shapes one">[[dag:births]]</div>
<p>Smoking may shorten the pregnancy, and a shorter pregnancy means a lighter baby. So the weeks lie <b>on the path</b>. Hold them constant and you answer another question: how much lighter are the babies <b>of the same age</b>? Neither answer is wrong. Only the label can be.</p>
<p>The graph also shows trouble that the file cannot solve: income, age, nutrition and illness may influence both smoking and weight, and the file does not contain them.</p>
[[code:r7_2||Two regressions, two questions]]
<h2>Read the result carefully</h2>
<p>Babies of smokers are 269 g lighter on average. Compared at the same number of weeks they are 175 g lighter. It is tempting to say that 94 g “go through” a shorter pregnancy. That needs one more assumption: that nothing hidden influences both the length of the pregnancy and the weight. Illness of the mother does exactly that, which turns the weeks into a collider.</p>
<p>19 births have no entry for smoking and were dropped. Women may hide that they smoke, and then some smokers sit in the comparison group and make the difference look smaller.</p>
<h2>Try to break it</h2>
<p>We cannot measure the hidden common causes. But we can ask how strong one of them would have to be to explain everything.</p>
[[code:r7_3||How strong must a hidden cause be?]]
<p>Suppose a hidden condition were 30 points more common among smokers. It would have to take away about 900 g from every baby it touches to explain the whole difference. That is a very large effect. So a single cause of this kind is unlikely to explain all of it, though several together could explain a part. This is a sensitivity analysis. It does not remove the doubt. It gives the doubt a size.</p>
<h2>Limits</h2>
<ul><li>114 smokers are few. The interval runs from 131 to 406 g.</li><li>Smoking is a yes or no here, not an amount.</li><li>The records contain live births only. If smoking also causes losses before birth, being born alive is a collider too.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Look only at births before week 37. What happens to the difference? Explain it with the graph, not with the numbers.</li><li>Take a claim from the news of this week. Draw its graph with five dots or fewer. Which back door did the article leave open?</li><li>Read the paper on the birth weight paradox and the one on collider bias in studies of COVID-19. For both, name the collider in one sentence.</li></ol>''',
papers=["greenland1999","hernandezdiaz2006","munafo2018","griffith2020"],
film=("The third thing","7 to 8 minutes",[
("0:00","Night. A rescue helicopter lands on a hospital roof. A hand writes a number on a board: 24 of 100. The hand hesitates over the next number: 7.","The faster they came, the more of them died."),
("0:50","A meeting room. A pen crosses out the word HELICOPTER. Cut to the accident sites, seen from above, sorted by how bad they are.","Nobody asked who was sent the helicopter."),
("1:50","The patients divide into two groups. In both, the helicopter column is now the shorter one.","One question, asked twice, turns the answer round."),
("2:50","A neonatal ward. Quiet. A chart from the 1960s and 70s: two curves that cross.","And then the same trick failed. For decades."),
("4:00","A small, light baby. Two doors behind it. When one opens, the other closes a little.","If you know one reason, you no longer need the other."),
("5:00","Three dots, two arrows. Fork, pipe, collider. Each is built from the scene we have just seen.","Three dots. Three shapes. The same numbers can come from all of them."),
("6:20","The table of numbers stays as it is while the drawing behind it changes, and with it the conclusion.","The data did not change. Your story did."),
("7:10","The pen from the meeting room. It draws an arrow before it writes a number.","Draw first."),
]),quiz="")

L["a5"]=dict(
lead="In “Maya bathed the dog because it was muddy”, you know at once what “it” is. A language model finds out with a small calculation that every word performs on every other word. This calculation, repeated many times, is the heart of the systems people now talk to.",
data=[],
understand='''
<h2>One word needs another</h2>
<p>Read these two sentences. “Maya bathed the dog because <b>it</b> was muddy.” “Maya bathed the dog because <b>she</b> had time.” To understand the short word, you look back. Not everywhere equally: you look at the words that could answer your question.</p>
<p>Older networks read a sentence like a person with a small notepad, one word after another, and had to squeeze everything so far into one note. Whatever did not fit was gone. Attention lets every word look at all the others directly.</p>
<h2>A library with soft answers</h2>
<p>You come to a library with a question. Every book has a label on its back and text inside. You compare your question with all labels, and take most from the books whose labels fit best.</p>
<ul><li>Your question is the <b>query</b>. The word “it” asks: which thing could be meant?</li><li>The labels are the <b>keys</b>. The word “dog” offers: I am an animal, a thing that can get muddy.</li><li>The texts are the <b>values</b>. They are what is passed on.</li></ul>
<p>A normal library gives you one book. Attention gives you a <b>mixture</b>: 70% of this one, 20% of that one, and a little of all the rest. That is what makes it possible to learn. A small change in the question makes a small change in the answer.</p>
[[sim:attention]]
<p class="small t2">The arrows here have two numbers each and were placed by hand so that you can see them. In a real model they have dozens to thousands of numbers, and nobody places them. They are found by training.</p>
<h2>Three things people get wrong</h2>
[[mis:Attention means that the model concentrates, like a person.||It is a weighted average. The name is a comparison, not a finding about minds.
The weights show why the model gave its answer.||They show where one step took numbers from. Whether that explains the answer is disputed. See Discover.
Attention reads from left to right.||It has no sense of order at all. The order must be added separately. You can prove that below in two lines.]]''',
master='''
<h2>The formula</h2>
[[eq:\\operatorname{Attention}(Q,K,V)=\\operatorname{softmax}\\!\\left(\\frac{QK^\\top}{\\sqrt{d_k}}\\right)V||Compare every question with every label, turn the scores into shares, and mix the contents by these shares.]]
[[sym:Q||queries, one row for each word that asks
K||keys, one row for each word that can be looked at
V||values, one row for each word: what is passed on
QK^\\top||a table of scores. Row i, column j: how well the question of word i fits the label of word j
d_k||how many numbers a query and a key have
\\operatorname{softmax}||turns one row of scores into positive shares that sum to 1]]
<p>All three tables come from the same words $X$, by three matrices that are learned: $Q=XW_Q$, $K=XW_K$, $V=XW_V$.</p>
<h2>From scores to shares</h2>
[[eq:\\operatorname{softmax}(s)_j=\\frac{e^{s_j}}{\\sum_k e^{s_k}}||Raise e to every score, then divide by the total.]]
<p>Three words with the scores 2, 1 and 0. The powers are 7.389, 2.718 and 1, together 11.107. The shares are 0.665, 0.245 and 0.090. Now divide the scores by $\\sqrt{4}=2$ first: the shares become 0.506, 0.307 and 0.186. The order is the same, but the choice is softer.</p>
<h2>Why the square root?</h2>
<p>Suppose that the numbers in a query $q$ and a key $k$ are independent, with mean 0 and variance 1. The score is $q\\cdot k=\\sum_{i=1}^{d_k}q_ik_i$. Each product has mean 0 and variance</p>
[[eq:\\operatorname{Var}(q_ik_i)=\\mathbb{E}[q_i^2]\\,\\mathbb{E}[k_i^2]-0=1\\cdot 1=1||Each product adds one unit of variance.]]
<p>Variances of independent terms add up, so $\\operatorname{Var}(q\\cdot k)=d_k$ and the typical score has the size $\\sqrt{d_k}$. With 1,024 numbers the scores are around ±32. The softmax then gives nearly everything to one word, and its slope is nearly zero, so training stands still. Dividing by $\\sqrt{d_k}$ brings the variance back to 1, whatever the size.</p>
[[code:a5_1||Attention in fifteen lines]]
<h2>From one step to a transformer</h2>
<ul><li><b>Mask.</b> A model that predicts the next word must not see it. Scores for later words are set to minus infinity, so their share is exactly 0.</li><li><b>Several heads.</b> The calculation runs several times side by side with different matrices, so that one head can follow grammar while another follows names. The results are joined and mixed.</li><li><b>Order.</b> Shuffle the words and every word gets the same result as before. So a signal for the position is added to the words or built into the scores.</li><li><b>The rest of the block.</b> After attention, each word passes through a small network of its own. Both steps add their result to what was there before, and the numbers are rescaled. Stack many such blocks and you have a transformer.</li></ul>
[[code:a5_2||Attention does not know the order]]
<h2>What it costs, and when it fails</h2>
<ul><li>Every word looks at every word. Twice the text means <b>four times</b> the table: $O(n^2 d)$ steps for $n$ words.</li><li>Shares always sum to 1. A head cannot say “nothing here helps me”. Models often learn to park the weight on an unimportant word instead.</li><li>Attention passes on what is in the text. It does not check whether it is true.</li></ul>
<h2>Exercises</h2>
[[ex:Add 100 to all three scores 2, 1 and 0. What happens to the shares?||Nothing. Each power is multiplied by e¹⁰⁰, and so is the total, so it cancels. Only differences between scores matter. That is also why the code may subtract the maximum first.]]
[[ex:A model works with texts of 1,000 words. You want 8,000. How much larger does the table of scores get?||64 times. Eight times as many rows and eight times as many columns.]]
[[ex:In a masked model, what does the first word look at?||Only at itself, with a share of 1. All others lie in its future.]]''',
discover='''
<h2>The question</h2>
<p>Two claims about attention are repeated everywhere. The first: dividing by $\\sqrt{d_k}$ is needed so that large models can learn. The second: the weights show you why the model answered as it did. One can be tested in a few seconds. The other has been argued about for years.</p>
<h2>Claim one: test it</h2>
<p>Draw random queries and keys of growing size. For each, ask how many of ten words really take part, and how strongly a weight reacts to its own score. Write down what you expect before you run it. This is simulated data: it tests the argument, not a real model.</p>
[[code:a5_3||What happens without the square root]]
<h2>Read the result carefully</h2>
<p>The spread of the scores follows $\\sqrt{d}$ exactly as derived. Without scaling, a query with 1,024 numbers uses hardly more than one of the ten words, and the learning signal falls to a twelfth. With scaling about seven words take part at every size.</p>
<p>But notice what was assumed: independent numbers with variance 1. That is roughly true when training begins. It is not true later, when the model has changed its matrices. So the argument explains why scaling helps at the <b>start</b>. It does not prove that this factor is the best one afterwards.</p>
<h2>Claim two: read both sides</h2>
<p>In 2019 one paper found that very different weights could lead to the same prediction, and concluded that attention is not an explanation. A second paper answered in the same year that this depends on what you ask of an explanation, and proposed other tests. Read them in this order. For each, write down:</p>
<ol><li>What exactly does the word “explanation” mean here?</li><li>Which experiment could have shown the opposite?</li><li>Which models were tested? Were they transformers?</li></ol>
<p>The last question matters. Results for one kind of network do not automatically hold for another.</p>
<h2>Limits</h2>
<ul><li>Our test has one head, no training and no language.</li><li>The papers are linked in their arXiv versions, which can differ in detail from the versions printed by the conferences.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Replace the random numbers by numbers with variance 4. Predict what happens to the scaled version, then check.</li><li>Divide by $d$ instead of $\\sqrt{d}$. What goes wrong in the other direction?</li><li>Measure the time that <code>attention</code> needs for 100, 200, 400 and 800 words. Does it really grow with the square? If not, why not?</li></ol>''',
papers=["bahdanau2014","vaswani2017","jain2019","wiegreffe2019","abnar2020"],
film=("What does “it” mean?","6 to 7 minutes",[
("0:00","A muddy dog in a bathtub, shot like a feature film. The sentence appears word by word, in the light of the window.","You never noticed that you solved a puzzle."),
("0:40","The word “it” stands alone in the dark. Around it, the other words at different distances.","This word means nothing by itself."),
("1:30","A reader with a notepad walks along a very long line of words and crosses out old notes to make room.","For years, machines read like this."),
("2:20","A library at night. One question. Many labels light up, some strongly, some faintly.","What if you could ask every word at once?"),
("3:20","Two arrows, a question and a label. The angle closes, the light rises. The scores become shares that fill one bar.","A question, a label, and how well they fit."),
("4:30","The bar with 4 numbers, 64, 1,024. The light collapses onto one word. A square root restores it.","The larger the arrows, the louder they shout. So we turn the volume down."),
("5:30","Hundreds of sentences, each drawing its own web. The webs stack and become a city seen from above.","Do this again and again. That is all it is. And that is a great deal."),
]),quiz="")
import lessons2
L.update(lessons2.L)
import lessons3,lessons4,lessons5,lessons6,lessons7,lessons8,lessons9,lessons10,lessons11,lessons12,lessons13,lessons14,lessons15,lessons16,lessons17
L.update(lessons3.L); L.update(lessons4.L); L.update(lessons5.L); L.update(lessons6.L); L.update(lessons7.L); L.update(lessons8.L); L.update(lessons9.L); L.update(lessons10.L); L.update(lessons11.L); L.update(lessons12.L); L.update(lessons13.L); L.update(lessons14.L); L.update(lessons15.L); L.update(lessons16.L); L.update(lessons17.L)
