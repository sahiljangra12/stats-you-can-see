"""The words of the films of the foundation lessons. Same form as scripts.py: shown text | spoken text."""
F3={}
F3["logic"]=dict(t="Four cards",s="Logic: what follows from what",L=[
("cold",["Four cards lie on a table. Each has a letter on one side, and a number on the other.","Somebody makes a claim. If there is a vowel on one side, there is an even number on the other."]),
("title",[]),
("task",["You see A, K, 4, and 7.|You see, ay, kay, four, and seven.","Which cards must you turn, to find out whether the claim is true?","Take a moment. And decide."]),
("trap",["Most people choose the A. That is right. There could be an odd number behind it.|Most people choose the ay. That is right. There could be an odd number behind it.","And many choose the 4. But whatever is behind the 4, the claim survives. Nobody said that only vowels have even numbers.|And many choose the four. But whatever is behind the four, the claim survives. Nobody said that only vowels have even numbers.","The card that matters is the 7. A vowel behind it, and the claim is broken.|The card that matters is the seven. A vowel behind it, and the claim is broken."]),
("worlds",["Do not trust me. Look at every world that is possible.","Four hidden sides, two possibilities each. Sixteen worlds. In twelve of them, the claim is false.","Turn only the A, and you miss some. Turn the A and the 4, and you still miss them.|Turn only the ay, and you miss some. Turn the ay and the four, and you still miss them.","Turn the A and the 7, and nothing escapes.|Turn the ay and the seven, and nothing escapes."]),
("rain",["It is the same with rain. If it rains, the street is wet.","The street is wet. So, did it rain? Not necessarily. Somebody may have washed a car.","But the street is dry. So it did not rain. That step is always safe."]),
("form",["If P, then Q. And: if not Q, then not P. Two sentences, one meaning.|If P, then Q. And, if not Q, then not P. Two sentences, one meaning.","Turn it around without the word not, and you have said something else."]),
("close",["Do not look for what agrees with you.","Look for the card that could prove you wrong."])])
F3["proof"]=dict(t="Forty times in a row",s="Proof: how to be certain",L=[
("cold",["Take a number. Multiply it by itself, add the number, and add 41.|Take a number. Multiply it by itself, add the number, and add forty-one.","One gives 43. Two gives 47. Three gives 53. All of them are prime.|One gives forty-three. Two gives forty-seven. Three gives fifty-three. All of them are prime."]),
("title",[]),
("euler",["It works for ten. It works for twenty. It works for thirty-nine.","Would you believe it now?","Forty gives 1,681. And that is 41 times 41.|Forty gives one thousand six hundred and eighty-one. And that is forty-one times forty-one.","Forty examples. And the rule is false."]),
("circle",["Or put points on a circle, and join them all. Count the pieces.","Two. Four. Eight. Sixteen.","And with six points? Not thirty-two. Thirty-one."]),
("stones",["So how can anyone ever be certain? Look at this.","One. One plus three is four. Plus five is nine. Plus seven is sixteen. Always a square.","But this time, you can see why. Each odd number lies around the last square, like an angle, and makes the next one.","It cannot fail at forty. It cannot fail at a million."]),
("domino",["This is called induction. Two things are enough.","The first one falls. And each one knocks over the next.","You never have to walk along the row."]),
("euclid",["More than two thousand years ago, Euclid asked whether the prime numbers end.","Take all the primes you know. Multiply them, and add one.","Divide by any of them, and one is left over. So there must be a prime that was not on your list.","Whatever the list was."]),
("close",["Examples can make you believe.","Only a reason can make you certain."])])
F3["functions"]=dict(t="A list of everything",s="Sets, functions and relations",L=[
("cold",["You hand in your coat, and you get a number. Later you hand in the number, and you get your coat.","It works because of one promise. For every number, exactly one coat."]),
("title",[]),
("promise",["That is all a function is. For everything that goes in, exactly one thing comes out.","Every country has one capital. That is a function.","A country and its languages? That is not. Which one should come out?"]),
("back",["Can you walk the arrows backwards?","Not if two of them end in the same place. And not if some place was never reached.","If everyone has a chair, and no chair is empty, you know that there are as many chairs as people. And you never had to count."]),
("list",["Now let us count something that never ends. Are there more fractions than whole numbers?","Walk through them along the diagonals, and give each new one a number.","Three sevenths gets number 29. Twenty-two sevenths, number 263.|Three sevenths gets number twenty-nine. Twenty-two sevenths, number two hundred and sixty-three.","Every fraction has its place. So there are exactly as many."]),
("cantor",["But then Georg Cantor found something that no list can hold.","Write down endless rows of zeros and ones. As many as you like.","Now walk down the diagonal, and change every sign.","This new row differs from the first in the first place, from the second in the second, and so on. It is not on your list. Whatever your list was."]),
("close",["Some infinities can be counted.","And some are larger."])])
F3["counting"]=dict(t="Seven bridges",s="Discrete mathematics",L=[
("cold",["In the old city of Königsberg, seven bridges crossed the river.|In the old city of Kernigsberg, seven bridges crossed the river.","And people wondered. Is there a walk that crosses each of them exactly once?"]),
("title",[]),
("forget",["Many had tried. Nobody had found one. In 1736, Leonhard Euler looked at the problem, and began to forget.|Many had tried. Nobody had found one. In seventeen thirty-six, Leonhard Oiler looked at the problem, and began to forget.","He forgot the houses. He forgot the length of the bridges. He forgot the shape of the island.","What was left were four points, and seven lines."]),
("odd",["Whenever you come to a place, you must also leave it. So its bridges are used up in pairs.","Only where you begin, and where you end, may one be left over.","Now count. Three. Five. Three. And three. Four odd places. There is no such walk."]),
("eight",["Build one more bridge, and only two odd places are left.","And suddenly, there is a walk."]),
("birthday",["The same art answers a question about a room full of people. How many must there be, before two of them probably share a birthday?","Most people say 183. The answer is 23.|Most people say a hundred and eighty-three. The answer is twenty-three.","Because it is not people that have to match. It is pairs. And 23 people make 253 pairs.|Because it is not people that have to match. It is pairs. And twenty-three people make two hundred and fifty-three pairs."]),
("cards",["Shuffle a pack of cards, and look at the order. Probably, nobody has ever seen it before.","There are so many orders that their number has 68 digits. And nobody had to count them. You only multiply.|There are so many orders that their number has sixty-eight digits. And nobody had to count them. You only multiply."]),
("close",["The art of counting","is knowing what you may forget."])])
F3["matrices"]=dict(t="Two arrows",s="Vectors and matrices",L=[
("cold",["Four numbers in a box. In school, it looks like a table that somebody forgot to explain.","But it is not a table. It is a movement."]),
("title",[]),
("arrows",["Draw a cat on squared paper. And two arrows. One step to the right, and one step up.","Now pull the two arrows somewhere else. The grid follows them. And the cat follows the grid.","The first column says where the right arrow ends. The second says where the up arrow ends. That is all a matrix is."]),
("moves",["It can stretch. It can turn. It can mirror. It can push everything sideways.","And one number tells you how much the area grows. The determinant."]),
("flat",["But look what happens when both arrows point the same way.","The whole paper is pressed onto a line. The area is zero.","Now nobody can say where a point came from. This movement cannot be undone."]),
("order",["Turn, then push. Or push, then turn. The cat does not end in the same place.","So with matrices, the order counts. Socks first, then shoes."]),
("prices",["And here it becomes dangerous. Three recipes, three bills. What do flour, sugar and butter cost?","If one recipe is almost a mixture of the other two, the paper is almost flat.","Then one single cent on a bill changes the price of butter by a whole unit. And nobody has made a mistake in the calculation."]),
("close",["Never ask only what the answer is.","Ask how much it trembles."])])
