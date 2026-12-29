"""The words of five films: studies, window, forecasts, world, next-word. Same form as scripts.py: shown text | spoken text."""
F12={}
F12["studies"]=dict(t="The drawer",s="Reviewing what is known",L=[
("cold",["One study is printed. How many are lying in the drawer?"]),
("title",[]),
("trials",["Does a vaccine protect against tuberculosis? 13 trials asked this question. And they gave 13 answers.|Does a vaccine protect against tuberculosis? Thirteen trials asked this question. And they gave thirteen answers.","One found that it prevents four of five cases. The largest one of all found nothing."]),
("weigh",["One could count heads. But an exact study should weigh more than a small one.","Put all of them on the scales, and about half of the cases are prevented. On average."]),
("why",["But a mean is not an answer yet. Why do they differ so much?","Look how far from the equator they took place. The further away, the better the protection."]),
("drawer",["Now take a remedy that does nothing. Many teams test it. Every dot is one study. The large ones on top.","Most of them find nothing. And nobody prints that. So the dots on the left disappear.","What is left looks like a success."]),
("fooled",["If nine of ten failures vanish, 86 of a hundred reviews find a clear effect. Of something that does nothing at all.|If nine of ten failures vanish, eighty-six of a hundred reviews find a clear effect. Of something that does nothing at all."]),
("close",["Do not only ask what the studies say.","Ask which ones are missing."])])
F12["window"]=dict(t="The window that wanders",s="How machines see",L=[
("cold",["A cat looks at a screen. And one single cell in its brain is waiting."]),
("title",[]),
("cell",["Two researchers showed it dots, for hours. The cell remained silent.","Then a faint line moved across the screen. The edge of a glass slide. And the cell went off."]),
("slide",["A machine can do the same. A picture is a table of numbers. Lay a small window on it. Minus on the left, plus on the right. Multiply, and add up.","Where light turns into dark, the answer is large. On a plain surface, it is zero."]),
("same",["And it is the same window everywhere. So it needs only a few numbers. And nobody writes them down. It learns them from examples."]),
("look",["This network says: a nine. But where does it look? Cover one field after the other.","Two fields decide. Without them, it does not see a nine any more."]),
("aim",["Now change each pixel a little. By chance, and 88 of a hundred digits are still right.|Now change each pixel a little. By chance, and eighty-eight of a hundred digits are still right.","The same small change, but aimed at the weak spot. 11.|The same small change, but aimed at the weak spot. Eleven."]),
("close",["It gives the right name.","That does not mean that it sees what you see."])])
F12["forecasts"]=dict(t="The same songs, eight times",s="Forecasts and recommendations",L=[
("cold",["Eight worlds. In each of them, the same songs. Which one becomes the hit?"]),
("title",[]),
("simple",["Begin with an easier question. What comes next? This is the carbon dioxide in the air, month by month.","The simplest answer: as last year. A better one: as last year, plus the growth."]),
("far",["One month ahead, this is hard to beat. But look five years ahead, and another method wins.","So the best forecast depends on how far you want to look."]),
("taste",["And what will you like next? Here are people and films. Most of the table is empty.","But a few hidden tastes are enough to fill the gaps. Two numbers for each person, two for each film."]),
("worlds",["In 2006, researchers let thousands of people choose among 48 unknown songs. In eight separate worlds, everybody saw what the others had taken.|In two thousand and six, researchers let thousands of people choose among forty-eight unknown songs. In eight separate worlds, everybody saw what the others had taken.","We have built this again. The same songs, the same beginning. And in these eight worlds, six different songs win."]),
("grow",["If nobody follows the others, the good songs win. The more people follow, the more luck decides at the beginning.","And a few songs take nearly everything."]),
("close",["What is shown gets chosen.","And what is chosen gets shown."])])
F12["world"]=dict(t="The good mean",s="When models meet the world",L=[
("cold",["The light reaches nearly everybody. Nearly."]),
("title",[]),
("hospital",["A program finds sick lungs in pictures. It is right in 92 of a hundred cases.|A program finds sick lungs in pictures. It is right in ninety-two of a hundred cases.","But most of the sick came from one large hospital. And its machine leaves a small mark in the corner. The program has learned the mark."]),
("move",["Take it to a new town, and it is right 64 times. Exchange the machines, and it is worse than a coin.|Take it to a new town, and it is right sixty-four times. Exchange the machines, and it is worse than a coin.","One could have noticed at home. Of the sick people in the small hospital, it found only 22 of a hundred. The mean kept quiet about it.|One could have noticed at home. Of the sick people in the small hospital, it found only twenty-two of a hundred. The mean kept quiet about it."]),
("towns",["And even an honest score can hurt. Two towns, the same limit for a loan. In the poorer one, honest people are refused far more often."]),
("shift",["So move the limit, until honest people run the same risk in both towns. But now, refused means something else here than there."]),
("prove",["The same limit. The same risk. The same meaning. If the towns differ, you cannot have all three. This can be proved."]),
("close",["Numbers can show what a choice costs.","Somebody still has to choose."])])
F12["next-word"]=dict(t="What comes next?",s="Building a language model",L=[
("cold",["Cover the rest of the line. Which letter comes next?"]),
("title",[]),
("game",["Claude Shannon played this game with his wife Mary. Sometimes the next letter is clear. Sometimes it could be many.","The more you know about the language, the less often you are surprised."]),
("count",["A machine can play it, too. It reads a book, and only counts. After these letters, what came next, and how often?"]),
("write",["Then let it write. If it looks back at nothing, this comes out. With one letter, this. With two. With three. With five.","It has never heard of a word. And still, it begins to sound like English."]),
("trap",["The further back it looks, the better it knows the book. But on new pages, it gets worse again.","It has begun to copy. With fourteen letters, 86 percent of what it writes stands word for word in the book.|It has begun to copy. With fourteen letters, eighty-six percent of what it writes stands word for word in the book."]),
("more",["More reading helps. Four times as much text, and the surprise falls by about half a bit. And again. And again. Large models live on this curve."]),
("close",["It says what usually comes next.","Whether it is true, you have to check."])])
