"""The words of five films: shrinkage, twins, growth, seventy, search. Same form as scripts.py: shown text | spoken text."""
F10={}
F10["shrinkage"]=dict(t="Wrong on purpose",s="Bias, variance and regularization",L=[
("cold",["This archer hits the same place every time. Only it is the wrong place."]),
("title",[]),
("two",["The other one is right on average. But no single arrow is near the centre.","One is always wrong in the same way. The other one scatters. Both count."]),
("april",["April 1970. Roberto Clemente has got a hit in 18 of his first 45 attempts. Forty percent. Will he go on like that?|April, nineteen seventy. Roberto Clemente has got a hit in eighteen of his first forty-five attempts. Forty percent. Will he go on like that?","Whoever is at the top of a list also had luck."]),
("pull",["So pull all eighteen numbers towards the middle. The best one down, the last one up.","For each player it looks unfair. But for sixteen of eighteen, it was closer to the truth. And the errors became three times smaller."]),
("thirty",["Models do the same. Here are thirty studies of one curve. Each follows its own accidents.","Now let every large weight cost something. The curves come together. A little wrong, all of them. And much closer."]),
("valley",["Without a price, the scatter is large. With too high a price, all are wrong in the same way.","In between, there is a valley."]),
("close",["Without bias is not the goal.","Close to the truth is."])])
F10["twins"]=dict(t="Looking for a twin",s="Matching and propensity scores",L=[
("cold",["Hundreds of keys. For one of them, you are looking for the twin."]),
("title",[]),
("harm",["A town offers a counsellor to people in debt. A year later, those who had one are worse off. By 11 points.|A town offers a counsellor to people in debt. A year later, those who had one are worse off. By eleven points.","So does it do harm?"]),
("who",["Look at who went. Those with the largest debts. They would have been worse off anyway."]),
("match",["So look for a twin for each of them. Somebody just as old, with just as much debt, who did not go.","One number is enough for this. How likely was it that somebody like this would go?","Against the twins, the counsellor helps. By four points. The truth in this example is five."]),
("nobody",["But some have no twin. Above a certain debt, everybody went.","For them, no calculation helps. One has to say: we do not know."]),
("nine",["And beware of a single answer. The same data, nine reasonable ways to choose twins.","From minus 1,600 dollars to plus 1,800.|From minus sixteen hundred dollars to plus eighteen hundred."]),
("close",["A twin is alike in everything that was written down.","Ask what was not."])])
F10["growth"]=dict(t="Rice on a chessboard",s="Data structures, algorithms and cost",L=[
("cold",["One grain of rice on the first square. Two on the second. Then four."]),
("title",[]),
("board",["The king laughs at the modest wish. The whole first row is a spoonful.","But the last square alone needs nine billion billion grains. More than the world harvests in centuries."]),
("ways",["Programs have the same problem. It does not matter how long they take today. It matters how the work grows."]),
("halve",["Look for one name among a million. From the beginning: up to a million looks.","In a sorted list, open the middle, and throw away one half. Again, and again. Twenty looks."]),
("pairs",["Compare each with each, and twice as many things take four times as long.","Try all selections, and every single further thing doubles the work. With sixty things, that is thirty-seven years."]),
("tour",["A van has to visit twelve towns. Forty million round trips are possible.","Remember what you already know, and 56,000 steps are enough. The same answer.|Remember what you already know, and fifty-six thousand steps are enough. The same answer."]),
("close",["A faster computer helps a little.","A better idea helps for ever."])])
F10["seventy"]=dict(t="Seventy per cent",s="Is it right, and does it know when it is not?",L=[
("cold",["Seventy percent rain, said the forecast."]),
("title",[]),
("one",["The next day, the sun shines. Was the forecast wrong?","One day cannot tell. Collect a hundred days on which it said seventy. On about thirty of them, it must stay dry."]),
("two",["Here are two forecasters. Asked for yes or no, both are right on 72 of a hundred days.|Here are two forecasters. Asked for yes or no, both are right on seventy-two of a hundred days.","But when the second one says five percent, it rains on 19 of a hundred.|But when the second one says five percent, it rains on nineteen of a hundred."]),
("fix",["He is not stupid. The order of his days is right. He only exaggerates.","A single number repairs him. It pulls every percentage back towards the middle."]),
("range",["And if you need a range? Take a thousand old cases. Measure how far off you were. Then take the width that covers nine of ten.","This works for any model. Without any bell curve."]),
("groups",["But look into the groups. The range for diamonds holds for all the small ones. And for only 60 percent of the large ones.|But look into the groups. The range for diamonds holds for all the small ones. And for only sixty percent of the large ones."]),
("close",["Do not only ask whether it is right.","Ask whether it knows when it is not."])])
F10["search"]=dict(t="The puzzle that cannot be solved",s="Reasoning machines",L=[
("cold",["Eight tiles and one gap. Push them, until the numbers are in order."]),
("title",[]),
("swap",["Only the last two are exchanged. It looks like a small thing. In 1880, people all over America tried it. Nobody managed.|Only the last two are exchanged. It looks like a small thing. In eighteen eighty, people all over America tried it. Nobody managed.","It cannot be done. Only one half of all arrangements can be reached."]),
("map",["How does one know that? Draw a map. Every arrangement is a place, and every push is a road.","A computer can visit every place. 181,440 of them. The exchanged one is not there.|A computer can visit every place. A hundred and eighty-one thousand, four hundred and forty of them. The exchanged one is not there."]),
("blind",["A blind search looks everywhere. One step away, two steps, three. It finds the shortest way. But it looks at almost everything."]),
("hunch",["Now give it a hunch. How far is each tile from its place, at least?","Go on where the way so far, plus the guess, is smallest. The same shortest way. After less than seven thousand places."]),
("greedy",["And whoever only listens to the hunch? He is there after 76 places. But he needs 57 moves, and not 31.|And whoever only listens to the hunch? He is there after seventy-six places. But he needs fifty-seven moves, and not thirty-one."]),
("close",["Thinking ahead does not mean trying everything.","It means knowing where not to look."])])
