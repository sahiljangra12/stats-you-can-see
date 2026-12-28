"""The words of five films: chance, envelope, workbench, examples, surprise. Same form as scripts.py: shown text | spoken text."""
F8={}
F8["chance"]=dict(t="Eight cups of tea",s="Hypothesis tests and power",L=[
("cold",["England, about 1920. A lady refuses a cup of tea. The milk was poured in second.|England, about nineteen twenty. A lady refuses a cup of tea. The milk was poured in second.","One can taste that, she says. Nobody quite believes her."]),
("title",[]),
("cups",["Eight cups. Four with the milk first, four with the tea first. The order is drawn by lot. She must find the four.","Somebody who only guesses has 70 ways to choose. One of them is right.|Somebody who only guesses has seventy ways to choose. One of them is right."]),
("idea",["This is the whole idea of a test. Suppose there is nothing. How often would chance do this well?","Once in 70. So one begins to doubt the nothing.|Once in seventy. So one begins to doubt the nothing."]),
("twenty",["But now test twenty ideas. All of them useless. One in twenty may pass, by custom.","And so, in 64 of a hundred cases, at least one of them looks like a discovery.|And so, in sixty-four of a hundred cases, at least one of them looks like a discovery."]),
("thousand",["A thousand ideas. A hundred are true. Take everything above the bar. You find 123. And 47 of them are nothing.|A thousand ideas. A hundred are true. Take everything above the bar. You find a hundred and twenty-three. And forty-seven of them are nothing.","Raise the bar until no false one gets in. Now you have lost 92 true ones.|Raise the bar until no false one gets in. Now you have lost ninety-two true ones."]),
("power",["So one must also ask: is my study large enough to see anything? With twenty people in each group, a small effect is noticed in 16 of a hundred studies.|So one must also ask: is my study large enough to see anything? With twenty people in each group, a small effect is noticed in sixteen of a hundred studies.","With 175, in 81.|With a hundred and seventy-five, in eighty-one."]),
("close",["Chance is generous.","Count how often you have asked it."])])
F8["envelope"]=dict(t="The sealed envelope",s="Experiments",L=[
("cold",["London, 1947. There is a new medicine against tuberculosis. And there is far too little of it.|London, nineteen forty-seven. There is a new medicine against tuberculosis. And there is far too little of it.","Who should get it?"]),
("title",[]),
("doctor",["A good doctor would choose with care. He would spare the weakest a hard treatment.","But then the treated were healthier from the start. Even a medicine that does nothing looks as if it helped."]),
("coin",["A coin has no reasons. It spreads everything evenly. Age, illness, courage. And also what nobody has thought of."]),
("envelopes",["So there are envelopes. Numbered, and closed. Only when a patient has been accepted, the next one is opened.","Nobody can know the lot beforehand. And so nobody can choose who comes in."]),
("result",["After six months. With the medicine, 4 of 55 have died. With bed rest alone, 14 of 52.|After six months. With the medicine, four of fifty-five have died. With bed rest alone, fourteen of fifty-two.","If the medicine did nothing, only the envelopes would have done this. In fewer than one of a hundred ways to deal them, the result is so clear."]),
("locks",["A trial has three locks. The lot. The envelope. And the blindfold, for those who judge.","Leave the last two open, and a treatment that does nothing succeeds in every fifth trial. Although the coin was fair.|Leave the last two open, and a treatment that does nothing succeeds in every fifth trial. Although the coin was fair."]),
("close",["The coin does not know more than the doctor.","That is why one can trust it."])])
F8["workbench"]=dict(t="A stranger at your desk",s="The scientist’s workbench",L=[
("cold",["Somebody finds your work interesting. She downloads your files. She presses start.","And then?"]),
("title",[]),
("nine",["More than nine thousand programs, published by researchers. Others tried to run them again.","74 of a hundred stopped with an error.|Seventy-four of a hundred stopped with an error."]),
("rot",["Hardly anyone had been careless. But a program stands on others. On twenty, on sixty. And each of them changes now and then.","If each one breaks something only three times in a hundred years, sixty of them survive five years practically never.|If each one breaks something only three times in a hundred years, sixty of them survive five years practically never."]),
("finger",["There are tools against this. The first one is a fingerprint. Forty signs, calculated from the content. Change one letter, and it is another one."]),
("chain",["Each version carries the fingerprint of the one before it. So the history becomes a chain.","If somebody quietly changes the first link, no later one fits any more."]),
("std",["And some differences make no noise. Six numbers. The same word, standard deviation. One library says 9.04, the other says 9.90.|And some differences make no noise. Six numbers. The same words, standard deviation. One library says nine point oh four, the other says nine point nine.","Both are right. They only mean something different."]),
("close",["The stranger is often you.","Two years later."])])
F8["examples"]=dict(t="The thousand and first morning",s="Learning from examples",L=[
("cold",["Every morning, a man comes and brings grain. On Mondays. In rain. In winter.","The chicken counts. After a thousand mornings, it is quite sure."]),
("title",[]),
("tally",["On the thousand and first morning, he does not bring grain.","The philosopher Bertrand Russell told this story in 1912. The chicken had not made a mistake in counting.|The philosopher Bertrand Russell told this story in nineteen twelve. The chicken had not made a mistake in counting."]),
("ask",["Machines learn from examples, too. The simplest way: look for the nearest cases, and do as they did."]),
("heart",["Ask only one neighbour, and the rule is right in every old case. It has learned them by heart. The exceptions, too.","In new cases, it is right 72 times in a hundred.|In new cases, it is right seventy-two times in a hundred."]),
("more",["Ask fifteen, and the exceptions are outvoted. 81.|Ask fifteen, and the exceptions are outvoted. Eighty-one.","Ask all of them, and it says the same everywhere. A coin."]),
("luck",["And beware of the best rule of many. Among a hundred thousand coins, one looks 80 percent right on fifty old cases.|And beware of the best rule of many. Among a hundred thousand coins, one looks eighty percent right on fifty old cases.","On five thousand cases, this luck is almost gone. That is why one can learn at all."]),
("shift",["All of this holds on one condition. That tomorrow comes from the same world as yesterday."]),
("close",["Do not only count the mornings.","Ask why the man comes."])])
F8["surprise"]=dict(t="The printer’s drawers",s="Information, entropy and KL divergence",L=[
("cold",["Around 1838, Alfred Vail needs an alphabet for the telegraph. Dots and dashes. Which letter gets the shortest sign?|Around eighteen thirty-eight, Alfred Vail needs an alphabet for the telegraph. Dots and dashes. Which letter gets the shortest sign?","The story goes that he walked into a printer’s shop, and looked at the drawers."]),
("title",[]),
("drawers",["A printer knows how many pieces of each letter he needs. The e has the fullest drawer. So the e becomes a single dot."]),
("bit",["A hundred years later, Claude Shannon turns this into a measure. News is what you did not expect.","A coin tells you one bit. One yes or no question. Something that happens once in eight times tells you three."]),
("entropy",["The surprise on average is called entropy. For 26 letters, all alike, 4.7 bits. For the letters as they really are, 4.16.|The surprise on average is called entropy. For twenty-six letters, all alike, four point seven bits. For the letters as they really are, four point one six."]),
("belief",["And if you expect the wrong thing? Somebody packs for the desert, and lives at the coast. Every day surprises him more than it should.","2.3 bits a day, only because of his belief. This is the KL divergence.|Two point three bits a day, only because of his belief. This is the K L divergence."]),
("morse",["So how good was the look into the drawers? Dealt by lot, a letter would last 11.2 units of time. In the alphabet, 9.0. The best possible is 8.6.|So how good was the look into the drawers? Dealt by lot, a letter would last eleven point two units of time. In the alphabet, nine point oh. The best possible is eight point six.","Only the o is expensive. Three dashes, for the fourth most frequent letter."]),
("close",["What is frequent should be short.","What is rare may take its time."])])
