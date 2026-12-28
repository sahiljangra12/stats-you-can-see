"""The remaining lessons, first part: foundations. Same form as lessons.py: formulas between $ signs, [[...]] blocks filled in by build.py."""
L={}
F=lambda t:(t,"2 to 3 minutes",[])   # the words of the films are in films/scripts3.py
L["m1"]=dict(
lead="Logic does not tell you what is true. It tells you what you may no longer deny once you have said yes to something else. That is less than people hope for, and it is the firmest ground there is.",
data=[],
understand=r'''
<h2>Four cards</h2>
<p>Four cards lie on the table. Each has a letter on one side and a number on the other. You see <b>A</b>, <b>K</b>, <b>4</b> and <b>7</b>. Somebody claims: if there is a vowel on one side, there is an even number on the other. Which cards must you turn to find out whether that is true?</p>
<p>Decide before you read on. Most people say A, or A and 4. The psychologist Peter Wason invented this task in the 1960s, and it has embarrassed clever people ever since.</p>
<p>The right answer is <b>A and 7</b>. Behind the A there could be an odd number. Behind the 7 there could be a vowel. The 4 does not matter: whatever is behind it, the claim survives. Nobody said that <b>only</b> vowels have even numbers.</p>
[[sim:cards]]
<h2>What “if” promises</h2>
<p>“If it rains, the street is wet.” This sentence is broken in one case only: it rains and the street is dry. If it does not rain, the sentence has promised nothing. A wet street on a sunny day does not contradict it. Somebody may have washed a car.</p>
[[table:If P then Q||P|Q|The promise||true|true|kept||true|false|broken||false|true|kept||false|false|kept]]
<h2>Two good steps and two bad ones</h2>
<ul><li><b>It rains, so the street is wet.</b> Good.</li><li><b>The street is dry, so it does not rain.</b> Good, and used far too seldom.</li><li><b>The street is wet, so it rains.</b> Bad. There are other ways to get wet.</li><li><b>It does not rain, so the street is dry.</b> Bad, for the same reason.</li></ul>
<h2>Three things people get wrong</h2>
[[mis:A logical argument has a true conclusion.||Only if what it starts from is true. Logic guards the way, not the starting point.
“If P then Q” is the same as “if Q then P”.||The second is the converse, and it needs its own reason. All dogs are animals.
The opposite of “all” is “none”.||The opposite of “all swans are white” is “at least one swan is not white”.]]''',
master=r'''
<h2>A table for every sentence</h2>
<p>Take statements that are either true or false, and join them with “not” ($\lnot$), “and” ($\land$), “or” ($\lor$) and “if … then” ($\Rightarrow$). Then the truth of the whole depends only on the truth of the parts, and one can simply list all cases.</p>
[[eq:P\Rightarrow Q\;\equiv\;\lnot P\lor Q\;\equiv\;\lnot Q\Rightarrow\lnot P||“If P then Q” says: P is false or Q is true. And that says the same as: if Q is false, then P is false.]]
[[code:m1_1||When is “if P then Q” true?]]
<p>The last form is called the <b>contrapositive</b>. It has the same table, so whoever proves one has proved the other. The <b>converse</b>, $Q\Rightarrow P$, has a different table.</p>
<h2>What makes an argument valid</h2>
<p>An argument is <b>valid</b> if there is no possible world in which all premises are true and the conclusion is false. So one does not have to feel whether it is right. One looks for a counterexample. With two statements there are only four worlds to search.</p>
[[code:m1_2||Search for a world that breaks the argument]]
<p>The last line answers the question of this lesson. From “P” and “not P” together, <b>everything</b> follows, because there is no world in which both are true, and so no counterexample. That is why one contradiction spoils a whole theory. And yes: a true statement can follow from a false one. Paris is in Italy, so Paris is in Europe. The step from the first to the second is fine.</p>
<h2>All and some</h2>
<p>Statements about many things need two more signs: $\forall$ for “for all” and $\exists$ for “there is”. Denying one produces the other:</p>
[[eq:\lnot\,\forall x\,P(x)\;\equiv\;\exists x\,\lnot P(x)||Not everything has the property. That means: there is something that does not have it.]]
<p>The order matters. “For everybody there is somebody who loves them” and “there is somebody who loves everybody” use the same words and say very different things.</p>
<h2>What you must believe</h2>
<ul><li><b>Every statement is true or false,</b> and not both. “This soup is hot” does not fit easily into that.</li><li><b>The words mean the same throughout.</b> Many bad arguments use one word in two senses.</li><li><b>“Or” includes both.</b> In logic, “tea or coffee” is also true if you take both.</li></ul>
<h2>Exercises</h2>
[[ex:“Whoever has a ticket may enter.” Lea may enter. Does she have a ticket?||One cannot know. The sentence does not say that a ticket is the only way. Perhaps children enter free.]]
[[ex:Write the contrapositive of: “If a number is divisible by 6, it is even.”||If a number is not even, it is not divisible by 6. It is true, because the original is true.]]
[[ex:What is the opposite of “Every patient got better”?||At least one patient did not get better. Not: no patient got better.]]''',
discover=r'''
<h2>The question</h2>
<p>Is it really necessary to turn A <b>and</b> 7? Could a cleverer choice do with one card? With arguments one can get lost. So let the machine write down every world that is possible and try every choice.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What is a world?</b> One hidden side for each of the four cards. With two possibilities each there are $2^4=16$ worlds.</li><li><b>What is a good choice?</b> One that notices the broken rule in <b>every</b> world in which it is broken.</li><li><b>What do you expect?</b> If you still believe in the 4, say so now.</li></ol>
[[code:m1_3||All worlds, all choices]]
<h2>Read the result carefully</h2>
<p>In 12 of the 16 worlds the rule is broken. No single card notices all of them. Among all pairs exactly one does: A and 7. The machine did not understand anything. It only failed to find a counterexample, after looking everywhere.</p>
<p>That works because there are 16 worlds. With 100 statements there would be $2^{100}$, more than any computer can list. Whether there is always a much faster way is one of the great open questions of mathematics. It is known under the name P versus NP.</p>
<h2>Try to break it</h2>
<ul><li>Add the card E or the card 9. Which cards must be turned now?</li><li>Change the rule to “a vowel if <b>and only if</b> an even number”. How many cards do you need?</li></ul>
<h2>Limits</h2>
<ul><li>We allowed only A and K, 4 and 7 on the hidden sides. More letters and numbers make more worlds and do not change the answer.</li><li>That people fail at this task does not show that they cannot think. With a rule from daily life, such as an age limit for beer, many more get it right.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Give the four cards to five people. Then give them the version with beer: “Whoever drinks beer must be over 18.” Cards: beer, cola, 25, 16. Compare.</li><li>Take a newspaper comment and write its argument as “if … then” lines. Which premise is missing?</li><li>Read what Wason concluded. Would you conclude the same?</li></ol>''',
papers=["wason1968","cook1971"],film=F("Four cards"),quiz="")

L["m2"]=dict(
lead="You can check a claim for a billion numbers and still be wrong. A proof does something else. In a few lines it closes every door at once, also those that nobody has ever seen.",
data=[],
understand=r'''
<h2>A formula that seems to work</h2>
<p>Take a number, multiply it by itself, add the number, add 41. For 1 you get 43, a prime. For 2 you get 47, a prime. For 3, 53. Leonhard Euler knew this in the 18th century. It works for 10, for 20, for 39. Forty times in a row.</p>
<p>Then comes 40: the result is 1,681, and that is 41 times 41. Not a prime.</p>
<p>Forty examples, and the claim is wrong. In daily life forty examples are plenty. In mathematics they are nothing, because there are always infinitely many more.</p>
<h2>One picture for all cases</h2>
<p>Add the odd numbers: 1, then 1 + 3 = 4, then 1 + 3 + 5 = 9. Always a square. Coincidence? Lay it out with stones. One stone is a square. To make the next larger square you put an angle around it: 3 stones, then 5, then 7. Every angle has two more than the last. So it must <b>always</b> be a square, and you do not have to check a single further case.</p>
[[sim:squares]]
<h2>The domino</h2>
<p>That is the idea of <b>induction</b>. Show two things: the first domino falls, and each one knocks over the next. Then all of them fall. You never have to walk along the row.</p>
<h2>Three things people get wrong</h2>
[[mis:Many examples are almost a proof.||They are a good reason to look for one. The next example can end the matter.
A proof must be long and full of signs.||A proof must leave no gap. Some need one drawing.
One counterexample is only an exception.||Against a claim about all, one counterexample is the end.]]''',
master=r'''
<h2>Three ways to be certain</h2>
<ul><li><b>Direct.</b> Go from what is given to what is claimed, one safe step at a time.</li><li><b>By contradiction.</b> Assume the opposite and follow it until something impossible happens.</li><li><b>By induction.</b> A first case, and a step from each case to the next.</li></ul>
<h2>First: why one cannot simply check</h2>
[[code:m2_1||Two patterns that break]]
<p>The second one is even meaner. Points on a circle, all joined by lines: 1, 2, 4, 8, 16 pieces. Everybody expects 32. It is 31.</p>
<h2>Induction, written down</h2>
[[eq:1+3+5+\dots+(2n-1)=n^2||The first n odd numbers add up to n times n.]]
<p><b>Start:</b> for $n=1$ the left side is 1 and the right side is 1. <b>Step:</b> suppose it is true for some $k$. The next odd number is $2k+1$. So the sum becomes</p>
[[eq:k^2+(2k+1)=(k+1)^2||The old square plus the next angle is the next square.]]
<p>and that is the claim for $k+1$. The start gives the case 1, the step gives 2, then 3, and so on without end.</p>
[[code:m2_2||The dominoes, and the step in general]]
<h2>Contradiction: a number that is no fraction</h2>
<p>Is there a fraction whose square is 2? Suppose there is one, $a/b$, reduced as far as possible. Then $a^2=2b^2$, so $a^2$ is even, and so $a$ is even, say $a=2c$. Then $4c^2=2b^2$, so $b^2=2c^2$, and $b$ is even too. But then one could have reduced the fraction by 2. We said that this was no longer possible. So there is no such fraction.</p>
<h2>What you must believe</h2>
<ul><li><b>The starting points.</b> Every proof begins with statements that are not proved: axioms.</li><li><b>The step works for every case,</b> also for the smallest. Most false inductions break between the first and the second domino.</li><li><b>Somebody has checked it.</b> A proof is certain, the person who wrote it is not.</li></ul>
<h2>Exercises</h2>
[[ex:Prove directly: the sum of two even numbers is even.||Even means 2a and 2b with whole numbers a and b. The sum is 2a + 2b = 2(a + b), again twice a whole number.]]
[[ex:Show by induction: 1 + 2 + … + n = n(n + 1)/2.||Start: 1 = 1·2/2. Step: k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2, the claim for k + 1.]]
[[ex:“All horses in a group have the same colour.” One horse: true. Take n + 1 horses: without the first they have one colour, without the last too, so all have it. Where is the mistake?||At the step from 1 to 2. Without the first and without the last there are two groups of one horse each, and they share no horse.]]''',
discover=r'''
<h2>The question</h2>
<p>Do the prime numbers end? They become rarer and rarer. Between 1 and 100 there are 25, and somewhere far out one could imagine the last one. Euclid gave the answer more than two thousand years ago, and his thought can be run as a program.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>The idea.</b> Take any list of primes, multiply them all and add 1. Divide the result by any prime of the list and 1 is left over. So the result has a prime factor that is <b>not</b> on the list.</li><li><b>What does it promise?</b> A new prime each time. It does not promise that the result itself is prime.</li><li><b>What do you expect?</b> Will the new primes come in order?</li></ol>
[[code:m2_3||Euclid’s machine for new primes]]
<h2>Read the result carefully</h2>
<p>The machine never stops delivering, but in a strange order: 2, 3, 7, 43, 13, 53, 5. The fourth result, 1,807, is not prime itself. It is 13 times 139. Many people remember the proof wrongly and believe that the product plus one is always prime. The smallest counterexample that begins with the primes in order is 30,031 = 59 · 509.</p>
<p>The program shows seven steps. That there is <b>always</b> a next one, no program can show. That is what the two lines of the idea do.</p>
<h2>Try to break it</h2>
<ul><li>Start with [3] or with [5] instead of [2]. Does it still work? Why must it?</li><li>Multiply and <b>subtract</b> 1. For which lists does that also work, and for which does it fail?</li></ul>
<h2>Limits</h2>
<ul><li>The numbers grow so fast that the machine soon needs very long. As a way to find primes it is useless. As a reason it is perfect.</li><li>Whether every prime appears in this sequence sooner or later is not known.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take 1, 2, 4, 8, 16, 31. Draw the circle with six points and count. Where does the doubling fail?</li><li>Find a rule in a puzzle or a game that you believe because it always worked. What would a proof have to show?</li><li>Read how Appel and Haken proved with a computer that four colours are enough for every map. Is a proof that nobody can read still a proof?</li></ol>''',
papers=["appel1977","robertson1996"],film=F("Forty times in a row"),quiz="")

L["m3"]=dict(
lead="Most people think a function is a formula. It is something simpler and larger: a promise to answer every question of a certain kind with exactly one answer.",
data=[],
understand=r'''
<h2>The cloakroom</h2>
<p>You hand in your coat and get a number. Later you hand in the number and get a coat. That works only because the attendant keeps a promise: for every number exactly one coat. She does not need a formula for that. She needs hooks.</p>
<p>This is a <b>function</b>: a set of things that can go in, a set of things that can come out, and for each thing that goes in <b>exactly one</b> that comes out.</p>
<ul><li>Country → capital, as a list: a function.</li><li>Country → language: not a function, because India has more than one.</li><li>Person → birthday: a function. Birthday → person: not one.</li></ul>
<h2>Two questions about the arrows</h2>
<p>Do two inputs ever share an output? If not, the function is <b>one-to-one</b>. Is every possible output reached? Then it is <b>onto</b>. Only if both are true can you walk every arrow backwards and undo it, as in the cloakroom.</p>
[[sim:arrows]]
<h2>Sets: what is in and what is not</h2>
<p>A <b>set</b> is a collection in which only one thing counts: whether something belongs to it. There is no order and nothing is in it twice. That sounds poor. All of mathematics can be built from it.</p>
<h2>Three things people get wrong</h2>
[[mis:A function needs a formula.||A table, a list or a machine is enough. Your phone book is a function.
Every function can be undone.||Only if no two inputs share an output. From a sum you cannot get back the numbers.
Two endless sets are equally large.||The fractions can be numbered 1, 2, 3 … and the points of a line cannot.]]''',
master=r'''
<h2>Written down</h2>
[[eq:f\colon A\to B,\qquad \text{for each } a\in A \text{ exactly one } f(a)\in B||f takes everything in A to something in B, and never to two things at once.]]
[[sym:A||the domain: everything that may go in
B||the codomain: everything that might come out
f(a)||what comes out for a
f^{-1}||the way back, if there is one]]
[[code:m3_1||Promise kept or broken?]]
<h2>Undoing and joining</h2>
<p>Two functions one after the other are again a function: $(g\circ f)(x)=g(f(x))$, first $f$, then $g$. If $f$ is one-to-one and onto, there is an inverse with $f^{-1}(f(x))=x$. This is what every encryption needs, and what no average has.</p>
<h2>How many are there?</h2>
<p>For each of the $a$ inputs one chooses freely among $b$ outputs:</p>
[[eq:\#\{f\colon A\to B\}=b^{\,a}||Outputs to the power of inputs.]]
[[code:m3_2||All functions between small sets]]
<p>From 3 things to 2 there is no one-to-one function: two things must share. This is called the <b>pigeonhole principle</b>. It sounds trivial and it decides hard questions. In a city with a million people two of them have exactly the same number of hairs on their head, because nobody has a million.</p>
<h2>Relations</h2>
<p>A <b>relation</b> only says which pairs belong together: is older than, speaks, is a neighbour of. If it is true for each thing with itself, works in both directions and is passed on from one to the next, it is an <b>equivalence</b>. Then it cuts the set into classes that do not overlap, like the remainders 0, 1 and 2 in the program.</p>
<h2>What you must believe</h2>
<ul><li><b>Belonging is clear.</b> For everything it must be settled whether it is in the set. “All large cities” is not a set.</li><li><b>Not every description makes a set.</b> Russell’s “set of all sets that do not contain themselves” leads to a contradiction. So one needs rules for building sets.</li></ul>
<h2>Exercises</h2>
[[ex:Is “person → mother” one-to-one? Is it onto the set of all people?||Neither. Brothers and sisters share a mother, and not everybody is a mother.]]
[[ex:f doubles a number, g adds 3. Calculate g(f(5)) and f(g(5)).||g(f(5)) = 13 and f(g(5)) = 16. The order matters.]]
[[ex:How many ways are there to answer a test with 10 questions, each with 4 choices?||A function from 10 questions to 4 answers: 4¹⁰ = 1,048,576.]]''',
discover=r'''
<h2>The question</h2>
<p>Are there more fractions than whole numbers? Between 1 and 2 alone there are infinitely many fractions, and not a single whole number. The answer seems obvious. Georg Cantor thought in the 1870s about what “as many” should mean at all, and decided: two sets are equally large if one can pair them off, one to one.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What would be a proof of “equally many”?</b> A list in which every fraction appears sooner or later.</li><li><b>How does one avoid getting stuck?</b> If you begin with 1/1, 1/2, 1/3 … you never come to 2/3. So walk along the diagonals: all fractions whose top and bottom add up to 2, then to 3, then to 4.</li><li><b>And is there anything that cannot be listed?</b> Guess first.</li></ol>
[[code:m3_3||A list of all fractions, and a row that is on no list]]
<h2>Read the result carefully</h2>
<p>3/7 stands at place 29 and 22/7 at place 263. Name any fraction, and it has a place. So there are exactly as many fractions as whole numbers.</p>
<p>The second half is stranger. The trick is from a later article by Cantor, of the 1890s; in 1874 he had shown the same in another way. Somebody gives you a list of endless rows of 0 and 1. Change the first sign of the first row, the second of the second, and so on. Your new row differs from each row on the list in at least one place. So it is missing, <b>whatever</b> the list was. There is no complete list. Some infinities are larger than others.</p>
<h2>Try to break it</h2>
<ul><li>Add the missing row to the top of the list and run it again. Is the list complete now?</li><li>Why does the same trick not show that the fractions cannot be listed? Write them as decimals and look at the new number.</li></ul>
<h2>Limits</h2>
<ul><li>The program shows seven rows with seven signs. The argument is about endless ones, and only the argument reaches them.</li><li>Is there an infinity between that of the whole numbers and that of the line? With the usual rules this can be neither proved nor refuted.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Find five functions in your day that have no formula. Which of them can be undone?</li><li>A web shop stores one address for each customer. Which customer breaks this function?</li><li>In Hilbert’s hotel all of the infinitely many rooms are taken. A guest arrives. Where does he sleep, and where do infinitely many new guests sleep?</li></ol>''',
papers=["cantor1874","cohen1963"],film=F("A list of everything"),quiz="")

L["m4"]=dict(
lead="Counting is easy until there is too much of it. Then you need the art of not counting: find the structure, multiply, and subtract what you took twice.",
data=[],
understand=r'''
<h2>Nobody has ever held your pack of cards</h2>
<p>Shuffle a pack of 52 cards well and lay it out. Very probably no human being has ever seen this order before. There are about $8\cdot10^{67}$ of them, a number with 68 digits. How does one know that without listing them? For the first place there are 52 cards, for the second 51, then 50. One multiplies.</p>
<h2>Two questions decide</h2>
<ul><li><b>Does the order count?</b> For a password yes, for a hand of cards no.</li><li><b>May something be repeated?</b> For a password yes, for people on chairs no.</li></ul>
[[table:Choose 2 of the 4 letters A, B, C, D||The question|Number|Why||Order counts, repeats allowed|16|4 · 4||Order counts, no repeats|12|4 · 3||Order does not count|6|4 · 3, divided by 2]]
<p>In the last line AB and BA are the same, so every pair was counted twice. Dividing takes that back.</p>
<h2>A room full of birthdays</h2>
<p>How many people must be in a room so that it becomes more likely than not that two share a birthday? Most people guess 183, half of 365. It is <b>23</b>. The reason is that what counts is not the people but the <b>pairs</b>. 23 people make 253 pairs, and each is a chance.</p>
[[sim:birthday]]
<h2>Points and lines</h2>
<p>Many questions become easier if you forget almost everything: draw a point for each thing, and a line where two have something to do with each other. Such a drawing is called a <b>graph</b>. Friends, streets, web pages and power lines all become the same kind of object.</p>
<h2>Three things people get wrong</h2>
[[mis:Three more letters make a password a little safer.||Each letter multiplies. Four more small letters make almost half a million times as many passwords.
A rare coincidence needs a special explanation.||Ask how many pairs could have coincided. Usually there were many.
Adding counts the union.||Whatever belongs to both has been counted twice.]]''',
master=r'''
<h2>Three formulas and one idea</h2>
[[eq:n^k,\qquad \frac{n!}{(n-k)!},\qquad \binom nk=\frac{n!}{k!\,(n-k)!}||With repeats. Without repeats but with order. Without order: divide by the k! orders of the same choice.]]
[[code:m4_1||The same four letters, three questions]]
<p>The idea behind them is the <b>product rule</b>: if there are $a$ ways for the first step and for each of them $b$ ways for the second, there are $a\cdot b$ ways in all. The rest is taking back what was counted more than once.</p>
<h2>Counting the opposite</h2>
<p>“At least two share a birthday” has many cases. “All are different” has one:</p>
[[eq:P(\text{shared})=1-\frac{365}{365}\cdot\frac{364}{365}\cdot\frac{363}{365}\cdots\frac{365-n+1}{365}||One minus the chance that each new person finds a day that is still free.]]
[[code:m4_2||Birthdays, and what is counted twice]]
<h2>Overlaps</h2>
[[eq:\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert||Add both, and subtract once what is in both.]]
<p>Of the numbers up to 1,000, 500 are divisible by 2 and 333 by 3. Together that would be 833. But 166 are divisible by both and were counted twice. It is 667.</p>
<h2>Graphs</h2>
<p>A graph is a set of points $V$ and a set of lines $E$ between them. The <b>degree</b> of a point is the number of lines that end there. Every line has two ends, so</p>
[[eq:\sum_{v\in V}\deg(v)=2\,\lvert E\rvert||Add up all degrees and you have counted every line twice.]]
<p>A small result that follows: at every party, the number of guests who have shaken an odd number of hands is even.</p>
<h2>What you must believe</h2>
<ul><li><b>Every case is counted once,</b> and none is forgotten. That is all, and it is the hard part.</li><li><b>If you want probabilities: all cases are equally likely.</b> Real birthdays are not spread evenly over the year. That makes a shared one even a little more likely.</li></ul>
<h2>Exercises</h2>
[[ex:Eight people all shake hands with each other once. How many handshakes?||8 · 7 / 2 = 28.]]
[[ex:How many five-digit numbers have no digit twice?||9 · 9 · 8 · 7 · 6 = 27,216. The first digit is not 0, so there are 9, and then 9 again because 0 is allowed.]]
[[ex:Of 40 students 25 play football, 18 play music and 7 do neither. How many do both?||33 do at least one. 25 + 18 − 33 = 10.]]''',
discover=r'''
<h2>The question</h2>
<p>In Königsberg, today Kaliningrad, seven bridges joined two banks, an island and a further piece of land. People wondered whether one could take a walk over each bridge exactly once. Nobody found one. In 1736 Euler showed why, and with it began the theory of graphs.</p>
<h2>Decide before you calculate</h2>
<ol><li><b>What may you forget?</b> The length of the bridges, the shape of the island, the houses. Only this remains: which piece of land is joined to which, and how often.</li><li><b>Euler’s thought.</b> Whoever comes to a piece of land must also leave it. So the bridges there are used up in pairs. Only at the beginning and at the end of the walk may one be left over.</li><li><b>What follows?</b> At most two places may have an odd number of bridges.</li></ol>
[[code:m4_3||Try every walk, then count the odd places]]
<h2>Read the result carefully</h2>
<p>All four places have an odd number of bridges: 3, 5, 3 and 3. The machine tried every walk and found none. With one bridge more, anywhere between two different places, only two odd places remain, and suddenly there is a walk.</p>
<p>The machine had to try. Euler only had to count to four. And his thought also works for a city with ten thousand bridges, where trying would never end.</p>
<h2>Try to break it</h2>
<ul><li>Where must bridges be added so that the walk also ends where it began?</li><li>Instead of every bridge once, visit every <b>place</b> once. That sounds just as easy. No simple rule is known for it.</li></ul>
<h2>Limits</h2>
<ul><li>Counting odd places shows when a walk is impossible. That there is always one otherwise, as long as everything hangs together, needs a second proof.</li><li>Our three extra bridges are examples, not all cases.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Draw your part of town as a graph. Can a street sweeper drive every street once without repeating one?</li><li>Ask 23 people for their birthday, or take the players and the referee of a football match. How often does it work in ten matches?</li><li>Read how Watts and Strogatz described networks in 1998. What do they count, and what do they forget?</li></ol>''',
papers=["diaconis1989","watts1998"],film=F("Seven bridges"),quiz="")

L["m5"]=dict(
lead="A matrix looks like a table to be filled in. It is a movement. It takes a whole picture and stretches, turns, tilts or flattens it, and the table only says where two arrows end up.",
data=[],
understand=r'''
<h2>Two arrows are enough</h2>
<p>Draw a cat on squared paper. Now take the paper by the arrow that points one step to the right and by the arrow that points one step up, and pull both somewhere else. The grid follows, and the cat follows the grid. If you know where these <b>two arrows</b> have gone, you know where every whisker is.</p>
<p>That is all a matrix of two rows and two columns says. The first column: here the right arrow ends. The second: here the up arrow ends.</p>
[[sim:grid]]
<h2>Vectors</h2>
<p>An arrow with a length and a direction, or simply a list of numbers: both are a <b>vector</b>. A place on a map is a list of two numbers. A person with height, weight and age is a list of three. A small picture is a list of thousands. One calculates with all of them in the same way.</p>
<h2>What such a movement can do</h2>
<ul><li><b>Stretch</b> and shrink.</li><li><b>Turn</b> and mirror.</li><li><b>Shear</b>, as one pushes a pile of paper sideways.</li><li><b>Flatten</b> everything onto a line. That one cannot be undone.</li></ul>
<p>What it cannot do: bend. Straight lines stay straight, and the origin stays where it is.</p>
<h2>Three things people get wrong</h2>
[[mis:A matrix is a table of data.||It can hold data. But its rules of calculation come from movements.
The order of two movements does not matter.||Put on your socks, then your shoes. First turning and then shearing is not the same as the other way round.
Every movement can be undone.||Not if it flattens. Then different arrows land in the same place, and nobody knows where they came from.]]''',
master=r'''
<h2>Multiplying is moving</h2>
[[eq:\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=x\begin{pmatrix}a\\c\end{pmatrix}+y\begin{pmatrix}b\\d\end{pmatrix}||Go x times along the first column and y times along the second.]]
<p>This is why the columns are the images of the two unit arrows: put in $x=1,\,y=0$ and the first column comes out.</p>
[[code:m5_1||Five movements of one square]]
<p>The number in the last column of the output is the <b>determinant</b>. It says by which factor areas grow. A minus sign means that the picture is mirrored. Zero means that it has been flattened.</p>
[[eq:\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc||The area of the shape that the unit square becomes, with a sign.]]
<h2>What makes a movement linear</h2>
[[eq:M(u+v)=Mu+Mv,\qquad M(c\,v)=c\,Mv||Adding first or moving first makes no difference. Nor does stretching.]]
<p>Exactly the movements with these two properties can be written as a matrix. That is the whole reason why matrices are everywhere.</p>
<h2>One after the other</h2>
<p>Multiplying two matrices means carrying out one movement after the other. $AB$ says: first $B$, then $A$. Read from right to left, as in $g(f(x))$.</p>
[[code:m5_2||Order, way back, and no way back]]
<p>The matrix that flattens has <b>rank</b> 1: from two dimensions only one is left. Two different arrows, $(2,0)$ and $(0,1)$, land in the same place.</p>
<h2>What you must believe</h2>
<ul><li><b>The world is linear, at least nearby.</b> Twice as much in gives twice as much out. For springs, prices and small angles that is often nearly true, for people seldom.</li><li><b>The numbers mean something together.</b> Whoever adds height and age gets a number and no meaning.</li></ul>
<h2>Exercises</h2>
[[ex:Where does (3, 2) go under the matrix with the columns (2, 0) and (1, 1)?||3 · (2, 0) + 2 · (1, 1) = (8, 2).]]
[[ex:A matrix has the columns (4, 2) and (6, 3). By which factor does it change areas?||4 · 3 − 6 · 2 = 0. Both columns point the same way, so everything lands on one line.]]
[[ex:M turns by 90 degrees to the left. What is M·M·M·M?||Four quarter turns are a full turn: everything is where it was. It is the identity.]]''',
discover=r'''
<h2>The question</h2>
<p>Three recipes, three bills, three unknown prices. Every bill is a mixture of prices, so “prices → bills” is a movement in three dimensions, and we want to go back. When does this work well, and when does it work only on paper?</p>
<h2>Decide before you calculate</h2>
<ol><li><b>When is there no way back?</b> If one recipe is a mixture of the others, it tells you nothing new.</li><li><b>And if it is <em>almost</em> a mixture?</b> Then there is a way back on paper. What does a bill that is wrong by one cent do to it?</li><li><b>Guess:</b> by how much will the price of butter change?</li></ol>
[[code:m5_3||From bills back to prices]]
<h2>Read the result carefully</h2>
<p>With three really different recipes we get 1.09, 2.64 and 8.27 for a kilo of flour, sugar and butter, and they add up again. In the second case the third recipe is the sum of the first two plus ten grams of butter. <b>One cent</b> of error in the bill changes the price of butter by a whole unit, from 8.27 to 9.27. Five cents, and sugar costs minus 1.74.</p>
<p>Nothing was calculated wrongly. The question was bad: the ten grams of butter have to carry the whole answer. The <b>condition number</b> warns of this. It says by how much a relative error can grow at most, here 524.</p>
<h2>Try to break it</h2>
<ul><li>Replace the ten grams by one gram. What does one cent do now?</li><li>Add a fourth recipe that is really different and use least squares, <code>np.linalg.lstsq</code>. Does it help?</li></ul>
<h2>Limits</h2>
<ul><li>The recipes and prices are invented.</li><li>The condition number describes the worst case. An error in a harmless direction does less.</li></ul>
<h2>Your own investigation</h2>
<ol><li>Take two shopping receipts with the same three products and different amounts. Can you find the prices of three products from two receipts? What does the movement do there?</li><li>In the experiment above, build a matrix that mirrors and turns in one step. Which determinant does it have?</li><li>In regression the same thing is called collinearity. Look for a study in which two columns say nearly the same. How large are the errors of their coefficients?</li></ol>''',
papers=["vonneumann1947","turing1948"],film=F("Two arrows"),quiz="")
