"""The words of five films: tools, trust, cluster, stream, land. Same form as scripts.py: shown text | spoken text."""
F14={}
F14["tools"]=dict(t="The open book",s="Search, tools and agents",L=[
("cold",["An exam. But this time, the books may lie on the table."]),
("title",[]),
("search",["You ask what the Caterpillar smokes. The machine does not have to remember. It goes to the shelf.","546 passages. Which one fits? Common words say nothing. Rare words say a lot. And there it is.|Five hundred and forty-six passages. Which one fits? Common words say nothing. Rare words say a lot. And there it is."]),
("words",["But look. You ask what the gardeners paint, and the book says painting. For a simple search, these are two different words.","So one also searches by meaning. What belongs together lies close together."]),
("loop",["Now give it tools. Think. Act. Look. And think again. This is an agent."]),
("chain",["Each step goes right in 95 of a hundred cases. That sounds excellent. But this task has twenty steps.|Each step goes right in ninety-five of a hundred cases. That sounds excellent. But this task has twenty steps.","Only 36 of a hundred reach the end.|Only thirty-six of a hundred reach the end.","Now let somebody look, and notice nine of ten mistakes. And it is 90.|Now let somebody look, and notice nine of ten mistakes. And it is ninety."]),
("order",["And one more thing. In a letter that it reads, there is an order. Give me the keys. To the machine, all of it is text."]),
("close",["Let it read everything.","But keep the keys yourself."])])
F14["trust"]=dict(t="I do not know",s="Evaluation, interpretability, safety",L=[
("cold",["One stranger points the way at once. The other one says: I am not sure. Whom do you trust?"]),
("title",[]),
("ink",["This network reads digits. 92 of a hundred are right.|This network reads digits. Ninety-two of a hundred are right.","Now show it the same ink, in a different order. There is no digit any more. And still, for nearly half of them, it says: I am more than ninety percent certain."]),
("guess",["Why does a machine not say, I don’t know? Think of a test at school. A wrong answer costs nothing. An empty line brings nothing. So you guess.","But let a wrong answer cost four points. Then it pays to be silent, below eighty percent."]),
("test",["Two machines. One is right in 80 percent of cases, the other one in 78. You ask fifty questions. In a third of such tests, the better one is not even ahead.|Two machines. One is right in eighty percent of cases, the other one in seventy-eight. You ask fifty questions. In a third of such tests, the better one is not even ahead."]),
("inside",["So open the box. Forty-eight cells. Which of them know the eight?","Switch off the three that shine the most. Then ten. Now hardly any eight is recognised.","And turn it round. Push a three towards the eight. The picture is the same. But the machine now sees an eight."]),
("close",["The most important answer is sometimes:","I do not know."])])
F14["cluster"]=dict(t="A thousand helpers",s="One job, many machines",L=[
("cold",["A thousand machines. And not one of them may see the whole book."]),
("title",[]),
("share",["Eight of them count the words of a book. Each one gets only its own lines. And makes a small list.","Then everybody tears the list into strips. Each word has one owner. And everybody knows who it is.","The owners add up. The same result, as if one had read it all."]),
("first",["If each one adds up first, and sends afterwards, only a quarter of the parcels are on their way."]),
("last",["But the job is finished only when the last one is finished. One in a hundred is slow today. With a hundred machines, it hits you in 63 of a hundred jobs.|But the job is finished only when the last one is finished. One in a hundred is slow today. With a hundred machines, it hits you in sixty-three of a hundred jobs.","The remedy: give the late piece to a second one, too. And take whatever comes first."]),
("breaks",["And something always breaks. In a hall with a thousand machines, one of them does, every day.","Begin again each time, and two hours become five. In bad cases, nineteen.","Keep the recipe instead. And bake only the lost piece again."]),
("close",["Do not hope that nothing breaks.","Work so that it does not matter."])])
F14["stream"]=dict(t="A river without an end",s="Data that never stop",L=[
("cold",["A river has no last drop. How do you take the average of something that never ends?"]),
("title",[]),
("push",["You do not have to keep the numbers. Remember the average, and how many there were. Each new one pushes it a little.","Carbon dioxide in the air, month by month. The average of everything is 344. But the air has long been at 371.|Carbon dioxide in the air, month by month. The average of everything is three hundred and forty-four. But the air has long been at three hundred and seventy-one.","So forget a little. And you stay close to now."]),
("late",["Somebody presses a button, inside a tunnel. The message comes out four minutes later. To which minute does it belong?","To the one in which it happened. But you have already counted that one."]),
("wait",["So wait a little. After five seconds, you have 97 of a hundred. After two minutes, more than 99. The last ones never seem to come.|So wait a little. After five seconds, you have ninety-seven of a hundred. After two minutes, more than ninety-nine. The last ones never seem to come.","Quick, or complete. You have to choose."]),
("coins",["And how many different people were there? Let each name throw coins, always the same ones. Whoever has ten heads in a row was probably not alone.","A thousand small numbers are enough for two hundred thousand visitors. And whoever comes twice changes nothing."]),
("close",["You cannot keep the river.","But you can know how high it stands."])])
F14["land"]=dict(t="Seven hundred kilometres up",s="Maps, land and food",L=[
("cold",["From here, one sees all the fields of the Earth. But not a single ear of corn."]),
("title",[]),
("light",["What does a satellite see? Light. A leaf swallows the red. But just beyond red, there is a light that it cannot use. It throws it back.","Compare the two. Water. Earth. Young corn. Dense corn. One number tells you how green the land is."]),
("field",["One field in Argentina. A machine has weighed the corn, every few metres.","The low ground is rich. The hilltop is poor. And fertiliser? In one year, it paid on the hill, and not in the valley. Two years later, it paid nowhere."]),
("pixel",["Now look at a valley with small farms. With pixels of ten metres, you find nearly all of them.","Thirty. A hundred. Two hundred and fifty. The fields are all still there. But in the statistics, they are gone."]),
("test",["And a map with colours everywhere. It explains 70 percent. Tested right beside places that it knows.|And a map with colours everywhere. It explains seventy percent. Tested right beside places that it knows.","Test it on strips that it has never seen. And it is 39.|Test it on strips that it has never seen. And it is thirty-nine."]),
("close",["The satellite sees every field.","The farmer knows hers."])])
