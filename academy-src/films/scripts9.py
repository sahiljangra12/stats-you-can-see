"""The words of five films: likelihood, counterfactual, testing, winner, backprop. Same form as scripts.py: shown text | spoken text."""
F9={}
F9["likelihood"]=dict(t="How many fish are in the lake?",s="Maximum likelihood",L=[
("cold",["How many fish are in this lake?","You cannot count them. But you have a net. And two days."]),
("title",[]),
("mark",["On the first day you catch 100, and give each one a small mark. Then you let them go.|On the first day you catch a hundred, and give each one a small mark. Then you let them go.","A week later you catch 80. Eight of them carry your mark.|A week later you catch eighty. Eight of them carry your mark."]),
("worlds",["Now turn the question round. In which lake would that be the least surprising?","With 300 fish, every third one would be marked. Far too many. With 4,000, you would hardly see a mark at all.|With three hundred fish, every third one would be marked. Far too many. With four thousand, you would hardly see a mark at all."]),
("hill",["Do this for every lake, and you get a hill. At the top stands one thousand.","The width says how sure you may be. From about 580 to 2,080, the lakes explain the catch nearly as well.|The width says how sure you may be. From about five hundred and eighty to two thousand and eighty, the lakes explain the catch nearly as well."]),
("light",["It also works where the mean fails. A lighthouse turns, and its flashes hit the shore at random places. Where does it stand?","Some of them land so far away that the mean never comes to rest. The likelihood finds the place."]),
("weeks",["And it can use half a fact. Forty-two patients, 1963. Some were still well when they were last seen.|And it can use half a fact. Forty-two patients, nineteen sixty-three. Some were still well when they were last seen.","Leave them out, and the drug looks three times worse than it was."]),
("close",["You will never see all the fish.","Ask which lake would not surprise you."])])
F9["counterfactual"]=dict(t="The other track",s="Potential outcomes",L=[
("cold",["The points stand to the left. The train goes left.","Where would it be now, if they had stood to the right?"]),
("title",[]),
("two",["For every person there are two results. One with the course, and one without.","One of them happens. The other one can never be seen. Not with better instruments, and not with more data."]),
("compare",["So one compares with others. But who comes to the course? Perhaps the keen ones. They would have done better anyway.","One sees twelve. The course has brought half a point."]),
("weak",["Or the office sends those who are doing worst. The course helps each of them. And still they are behind.","One sees minus eight. And everything was measured correctly."]),
("lot",["Now let a lot decide. There are 70 ways to draw four of eight. Sometimes one sees too much, sometimes too little.|Now let a lot decide. There are seventy ways to draw four of eight. Sometimes one sees too much, sometimes too little.","On average over all of them, exactly the truth. Two."]),
("jobs",["The United States, in the 1970s. A job programme. Because there was a lot, one knows what it brought. About 1,800 dollars a year.|The United States, in the nineteen seventies. A job programme. Because there was a lot, one knows what it brought. About eighteen hundred dollars a year.","Take people from a survey for comparison, and the same programme seems to have cost 635.|Take people from a survey for comparison, and the same programme seems to have cost six hundred and thirty-five."]),
("close",["There is only one train.","So choose with care who stands in for the other."])])
F9["testing"]=dict(t="A number without a unit",s="Code you can trust",L=[
("cold",["September 1999. After nine months, a spacecraft arrives at Mars.|September, nineteen ninety-nine. After nine months, a spacecraft arrives at Mars.","It disappears behind the planet. Nobody ever hears from it again."]),
("title",[]),
("units",["One program had calculated in pounds of force. The next one expected newtons. Nothing complained.","A number without a unit always fits. It was only too small. By a factor of 4.45.|A number without a unit always fits. It was only too small. By a factor of four point four five."]),
("path",["The plan was to pass at 226 kilometres. Below 80, the craft could not survive.|The plan was to pass at two hundred and twenty-six kilometres. Below eighty, the craft could not survive.","It came in at 57.|It came in at fifty-seven."]),
("search",["How does one find such mistakes before? Not only with an example that works. Say what must always be true, and let the computer look for a case against it.","It finds two numbers. And makes them smaller, until you see the mistake at a glance."]),
("plant",["And who tests the tests? Put in mistakes on purpose. Twelve small ones.","Three tests run every line of the program. And they notice only seven."]),
("edge",["The ones that stay alive sit on the border. Is somebody of 18 a child? Is somebody of 65 old?|The ones that stay alive sit on the border. Is somebody of eighteen a child? Is somebody of sixty-five old?","Stand exactly there, and you find all twelve."]),
("close",["A wrong program does not look wrong.","Ask it something you already know."])])
F9["winner"]=dict(t="The top of the list",s="Choosing a model honestly",L=[
("cold",["The winner.","He knows nothing at all."]),
("title",[]),
("game",["A competition. Four thousand questions, yes or no. Half of them count for a public list. The other half decides, at the end.","Our player tosses a coin for each answer. He hands it in, and looks at the list."]),
("keep",["Fifty-one percent? He keeps the sheet. Forty-nine? He throws it away. In the end, the sheets he has kept may vote."]),
("climb",["After a hundred attempts, he is at 56 percent. After a thousand, at 66. The top of the list.|After a hundred attempts, he is at fifty-six percent. After a thousand, at sixty-six. The top of the list.","And on the hidden answers? 51. A coin.|And on the hidden answers? Fifty-one. A coin."]),
("many",["Whoever tries forty settings, and reports the best one, does the same. The winner was also the luckiest.","In pure noise, he still finds 57 percent.|In pure noise, he still finds fifty-seven percent."]),
("folds",["So divide the data. Ten parts, and each one is the exam once.","And if two models are nearly equal, take the simpler one. Degree five wins. Degree three is better."]),
("close",["The exam is not for practice.","Look at it once."])])
F9["backprop"]=dict(t="The blame runs backwards",s="How a network learns",L=[
("cold",["The hand at the end of this clock is a little wrong.","How far must you turn the first wheel?"]),
("title",[]),
("ratio",["You need not try. The first wheel moves the second three times as far. That one moves the hand twice as far.","The ratios multiply. Six."]),
("net",["A neural network is such a clock, with very many wheels. An example runs through it, and out comes an answer. At first, nonsense.","So compare, and pass the blame back. From layer to layer. Until every weight knows its share."]),
("ring",["Then each weight takes a small step against its blame. And again. And again.","Four cells are enough to learn a ring. No straight line can do that."]),
("fade",["But on its way, the blame is multiplied in every layer. With the old bend, by a quarter at most. After twenty layers, hardly a trillionth is left.","The first layers learn nothing. And no error message appears."]),
("root",["With a simpler bend, and weights of size one, a thousandth arrives. With size two, a thousand times too much.","In between, at the root of two, it arrives unchanged."]),
("close",["Something is wrong at the end.","Learning means finding out who can change it."])])
