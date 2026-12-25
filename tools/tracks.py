# Lessons for the "Learn to code" section. Each: title, words (html), code, files, task, check, solution
PY=[
("Your first lines","""<p>Code is a list of instructions, read from top to bottom. <code>=</code> stores a value under a name. <code>print()</code> shows it.</p><p>Change a number below and press <b>Run</b>.</p>""",
"""price = 240
quantity = 3
cost = price * quantity

print("Three phones cost", cost)""","","A train ticket costs 18. Six friends travel. Store the total cost in <code>total</code>.",
"# write your line here\ntotal = \n\nprint(total)","total == 108","ticket = 18\nfriends = 6\ntotal = ticket * friends\n\nprint(total)"),
("Lists and loops","""<p>A <b>list</b> holds many values. A <b>loop</b> visits them one by one. <code>sum()</code> adds them and <code>len()</code> counts them, so the average is <code>sum(x) / len(x)</code>.</p><p>These are real life expectancies in 2007: Brazil, China, India, Japan, Nigeria.</p>""",
"""years = [72.390, 72.961, 64.698, 82.603, 46.859]

for y in years:
    print(y)

print("Average:", sum(years) / len(years))""","","Count how many of the five are above 70. Store it in <code>above</code>.",
"years = [72.390, 72.961, 64.698, 82.603, 46.859]\nabove = 0\n\nfor y in years:\n    if y > 70:\n        pass   # replace this line: add 1 to above\n\nprint(above)","above == 3","years = [72.390, 72.961, 64.698, 82.603, 46.859]\nabove = 0\n\nfor y in years:\n    if y > 70:\n        above = above + 1\n\nprint(above)"),
("Open a real table","""<p><b>pandas</b> is the Python tool for tables. <code>read_csv</code> opens a file. <code>head()</code> shows the first rows.</p><p>This file has one row for each country in each year, from 1952 to 2007.</p>""",
"""import pandas as pd

world = pd.read_csv("gapminder.csv")
world.head()""","python/gapminder.csv","How many rows does the table have? Store it in <code>rows</code>. (<code>world.shape</code> gives rows, then columns.)",
"import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\n\nrows = \nprint(rows)","rows == 1704","import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\n\nrows = world.shape[0]\nprint(rows)"),
("Look before you calculate","""<p>Before any maths, ask four things: What is one row? What are the columns? What values are normal? Is anything missing?</p>""",
"""import pandas as pd
world = pd.read_csv("gapminder.csv")

print(world.dtypes)
print()
print("Years:", world["year"].unique())
print("Empty cells:", world.isna().sum().sum())
world.describe().round(1)""","python/gapminder.csv","How many different countries are in the table? Store it in <code>countries</code>. (Try <code>.nunique()</code>.)",
"import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\n\ncountries = \nprint(countries)","countries == 142","import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\n\ncountries = world[\"country\"].nunique()\nprint(countries)"),
("Choose rows and columns","""<p>Put a condition in square brackets to keep only the rows you want. Two equals signs, <code>==</code>, ask a question: is it equal?</p>""",
"""import pandas as pd
world = pd.read_csv("gapminder.csv")

latest = world[world["year"] == 2007]
top = latest.sort_values("life_expectancy", ascending=False)
top[["country", "life_expectancy", "gdp_per_person"]].head(5)""","python/gapminder.csv","Which country had the <b>lowest</b> life expectancy in 2007? Store its name in <code>lowest</code>.",
"import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\nlatest = world[world[\"year\"] == 2007]\n\norder = latest.sort_values(\"life_expectancy\")\nlowest = \nprint(lowest)","lowest == 'Swaziland'","import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\nlatest = world[world[\"year\"] == 2007]\n\norder = latest.sort_values(\"life_expectancy\")\nlowest = order[\"country\"].iloc[0]\nprint(lowest)"),
("Make a new column","""<p>You can do maths with whole columns at once. Here, people × money per person gives the size of each economy.</p>""",
"""import pandas as pd
world = pd.read_csv("gapminder.csv")

world["economy_billion"] = world["population"] * world["gdp_per_person"] / 1e9

latest = world[world["year"] == 2007]
latest.sort_values("economy_billion", ascending=False)[["country", "economy_billion"]].head(6).round(0)""","python/gapminder.csv","Add a column <code>population_million</code> to <code>world</code>.",
"import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\n\n# add the new column here\n\nworld.head()","'population_million' in world and abs(world['population_million'].iloc[0]*1e6 - world['population'].iloc[0]) < 1","import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\n\nworld[\"population_million\"] = world[\"population\"] / 1e6\n\nworld.head()"),
("Group and summarise","""<p><code>groupby</code> splits the table into groups, does the same sum in each group, and puts the answers together.</p>""",
"""import pandas as pd
world = pd.read_csv("gapminder.csv")
latest = world[world["year"] == 2007]

latest.groupby("continent")["life_expectancy"].agg(["count", "mean", "min", "max"]).round(1)""","python/gapminder.csv","Find the <b>median</b> <code>gdp_per_person</code> of each continent in 2007. Store it in <code>typical</code>.",
"import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\nlatest = world[world[\"year\"] == 2007]\n\ntypical = \ntypical","abs(typical['Asia'] - latest[latest.continent=='Asia'].gdp_per_person.median()) < 0.01","import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\nlatest = world[world[\"year\"] == 2007]\n\ntypical = latest.groupby(\"continent\")[\"gdp_per_person\"].median()\ntypical"),
("Draw it","""<p>A picture shows what a table hides. Each dot is one country. The money axis is stretched (a log scale) so that poor and rich countries both fit.</p>""",
"""import pandas as pd
import matplotlib.pyplot as plt
world = pd.read_csv("gapminder.csv")
latest = world[world["year"] == 2007]

for name, part in latest.groupby("continent"):
    plt.scatter(part["gdp_per_person"], part["life_expectancy"], s=40, alpha=0.75, label=name)

plt.xscale("log")
plt.xlabel("Income per person (dollars)")
plt.ylabel("Life expectancy (years)")
plt.title("Richer countries live longer, 2007")
plt.legend()
plt.show()""","python/gapminder.csv","Put all years for one country in <code>mine</code>, then draw its life expectancy as a line. Any country works.",
"import pandas as pd\nimport matplotlib.pyplot as plt\nworld = pd.read_csv(\"gapminder.csv\")\n\nmine = world[world[\"country\"] == \"\"]   # write a country\n\nplt.plot(mine[\"year\"], mine[\"life_expectancy\"], marker=\"o\")\nplt.show()","len(mine) == 12 and mine['country'].nunique() == 1","import pandas as pd\nimport matplotlib.pyplot as plt\nworld = pd.read_csv(\"gapminder.csv\")\n\nmine = world[world[\"country\"] == \"India\"]\n\nplt.plot(mine[\"year\"], mine[\"life_expectancy\"], marker=\"o\")\nplt.show()"),
("Missing values","""<p>Real tables have holes. pandas writes them as <code>NaN</code> and quietly skips them when it averages. So always ask: <b>who is missing?</b></p><p>This table is about 2022. For some places, nobody recorded the income.</p>""",
"""import pandas as pd
c = pd.read_csv("countries_2022.csv")

print("Missing income:", c["gdp_per_person"].isna().sum(), "of", len(c))

missing = c[c["gdp_per_person"].isna()]
print("Median population if missing:", missing["population"].median())
print("Median population if known:  ", c[c["gdp_per_person"].notna()]["population"].median())""","python/countries_2022.csv","Which continent has the most missing incomes? Store its name in <code>answer</code>. (<code>value_counts()</code> helps.)",
"import pandas as pd\nc = pd.read_csv(\"countries_2022.csv\")\nmissing = c[c[\"gdp_per_person\"].isna()]\n\nprint(missing[\"continent\"].value_counts())\nanswer = \"\"","answer.strip().lower() == missing['continent'].value_counts().index[0].lower()","import pandas as pd\nc = pd.read_csv(\"countries_2022.csv\")\nmissing = c[c[\"gdp_per_person\"].isna()]\n\nprint(missing[\"continent\"].value_counts())\nanswer = \"North America\""),
("Join two tables","""<p>Questions often need two tables. <code>merge</code> matches rows by a shared column. <code>indicator=True</code> tells you which rows found no partner. Check it every time.</p>""",
"""import pandas as pd
life = pd.read_csv("gapminder.csv")
life = life[life["year"] == 2007][["country", "life_expectancy"]]
carbon = pd.read_csv("countries_2022.csv")[["country", "co2_per_person"]]

both = life.merge(carbon, on="country", how="left", indicator=True)
print(both["_merge"].value_counts())
both[both["_merge"] == "left_only"][["country"]]""","python/gapminder.csv,python/countries_2022.csv","Some names do not match, such as <code>Swaziland</code> and <code>Eswatini</code>. Rename it in <code>life</code>, join again, and store the number of countries still without a partner in <code>left</code>.",
"import pandas as pd\nlife = pd.read_csv(\"gapminder.csv\")\nlife = life[life[\"year\"] == 2007][[\"country\", \"life_expectancy\"]]\ncarbon = pd.read_csv(\"countries_2022.csv\")[[\"country\", \"co2_per_person\"]]\n\nlife[\"country\"] = life[\"country\"].replace({\"Swaziland\": \"\"})\nboth = life.merge(carbon, on=\"country\", how=\"left\", indicator=True)\nleft = (both[\"_merge\"] == \"left_only\").sum()\nprint(left)","'Eswatini' in set(life['country']) and left == (both['_merge']=='left_only').sum()","import pandas as pd\nlife = pd.read_csv(\"gapminder.csv\")\nlife = life[life[\"year\"] == 2007][[\"country\", \"life_expectancy\"]]\ncarbon = pd.read_csv(\"countries_2022.csv\")[[\"country\", \"co2_per_person\"]]\n\nlife[\"country\"] = life[\"country\"].replace({\"Swaziland\": \"Eswatini\"})\nboth = life.merge(carbon, on=\"country\", how=\"left\", indicator=True)\nleft = (both[\"_merge\"] == \"left_only\").sum()\nprint(left)"),
("Write your own tool","""<p>A <b>function</b> is a recipe with a name. Write it once and use it many times. This one takes a spoon: a random sample from any table.</p>""",
"""import pandas as pd
world = pd.read_csv("gapminder.csv")
latest = world[world["year"] == 2007]

def spoon(table, column, n):
    picked = table.sample(n)
    return picked[column].mean()

print("Truth:", round(latest["life_expectancy"].mean(), 1))
for i in range(5):
    print("Spoon:", round(spoon(latest, "life_expectancy", 30), 1))""","python/gapminder.csv","Write a function <code>gap(numbers)</code> that returns the biggest value minus the smallest.",
"def gap(numbers):\n    return \n\nprint(gap([4, 9, 2]))","gap([4,9,2]) == 7 and gap([10,-5]) == 15","def gap(numbers):\n    return max(numbers) - min(numbers)\n\nprint(gap([4, 9, 2]))"),
("Mini project: did lives get longer?","""<p>Now a whole question, from start to finish: <b>Between 1952 and 2007, where did life expectancy rise the most?</b></p><p>One row will be one country. Notice what we do at the end: we look for the exceptions.</p>""",
"""import pandas as pd
import matplotlib.pyplot as plt
world = pd.read_csv("gapminder.csv")

wide = world.pivot(index="country", columns="year", values="life_expectancy")
wide["gain"] = wide[2007] - wide[1952]
wide = wide.join(world.drop_duplicates("country").set_index("country")["continent"])

wide.boxplot(column="gain", by="continent", grid=False)
plt.suptitle("")
plt.title("Extra years of life, 1952 to 2007")
plt.ylabel("Years gained")
plt.show()

wide.sort_values("gain")[["continent", "gain"]].round(1).head(4)""","python/gapminder.csv","Two countries went backwards. Store how many countries have a negative gain in <code>worse</code>, then write one sentence of your own about what you would ask next.",
"import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\nwide = world.pivot(index=\"country\", columns=\"year\", values=\"life_expectancy\")\nwide[\"gain\"] = wide[2007] - wide[1952]\n\nworse = \nprint(worse)\n# My next question:","worse == 2","import pandas as pd\nworld = pd.read_csv(\"gapminder.csv\")\nwide = world.pivot(index=\"country\", columns=\"year\", values=\"life_expectancy\")\nwide[\"gain\"] = wide[2007] - wide[1952]\n\nworse = (wide[\"gain\"] < 0).sum()\nprint(worse)\n# My next question: what happened in those two countries?"),
]
RL=[
("Your first lines","""<p>R was made for statistics. The arrow <code>&lt;-</code> stores a value under a name. Write the name alone to see it.</p>""",
"""price <- 240
quantity <- 3
cost <- price * quantity

cost""","","A bus seats 45 people. A school hires 4 buses. Store the number of seats in <code>seats</code>.",
"# write your line here\nseats <- \n\nseats","seats == 180","seats <- 45 * 4\n\nseats"),
("Many numbers at once","""<p><code>c()</code> combines values into a <b>vector</b>. R works on the whole vector in one go, with no loop.</p><p>These are the body masses, in grams, of six real penguins.</p>""",
"""mass <- c(3750, 3800, 3250, 3450, 3650, 3625)

mass / 1000        # every value, in kilograms
mean(mass)
length(mass)""","","How many of the six are heavier than 3500 grams? Store it in <code>heavy</code>. (<code>sum(mass &gt; 3500)</code> counts the TRUEs.)",
"mass <- c(3750, 3800, 3250, 3450, 3650, 3625)\n\nheavy <- \nheavy","heavy == 4","mass <- c(3750, 3800, 3250, 3450, 3650, 3625)\n\nheavy <- sum(mass > 3500)\nheavy"),
("Open a real table","""<p><code>read.csv</code> opens a file as a <b>data frame</b>, R's word for a table. One row here is one penguin, measured near Palmer Station in Antarctica.</p>""",
"""penguins <- read.csv("penguins.csv")

head(penguins)
dim(penguins)      # rows, then columns""","r/penguins.csv","Store the number of penguins in <code>n</code>. (<code>nrow()</code> counts rows.)",
"penguins <- read.csv(\"penguins.csv\")\n\nn <- \nn","n == 344","penguins <- read.csv(\"penguins.csv\")\n\nn <- nrow(penguins)\nn"),
("Look before you calculate","""<p><code>str</code> shows what each column is. <code>summary</code> shows normal values and counts the missing ones, written as <code>NA</code>.</p>""",
"""penguins <- read.csv("penguins.csv")

str(penguins)
summary(penguins$body_mass_g)
table(penguins$species)""","r/penguins.csv","How many penguins come from the island <code>Dream</code>? Store it in <code>dream</code>.",
"penguins <- read.csv(\"penguins.csv\")\n\ndream <- \ndream","dream == 124","penguins <- read.csv(\"penguins.csv\")\n\ndream <- sum(penguins$island == \"Dream\")\ndream"),
("Choose rows and columns","""<p>Square brackets mean <code>[rows, columns]</code>. Leave one side empty to keep everything. <code>subset</code> says the same thing in friendlier words.</p>""",
"""penguins <- read.csv("penguins.csv")

penguins[1:3, c("species", "body_mass_g")]

big <- subset(penguins, body_mass_g > 5800)
big[, c("species", "island", "body_mass_g")]""","r/penguins.csv","Keep only the species <code>Gentoo</code> and store the smaller table in <code>gentoo</code>.",
"penguins <- read.csv(\"penguins.csv\")\n\ngentoo <- \nnrow(gentoo)","nrow(gentoo) == 124 && unique(gentoo$species) == 'Gentoo'","penguins <- read.csv(\"penguins.csv\")\n\ngentoo <- subset(penguins, species == \"Gentoo\")\nnrow(gentoo)"),
("Missing values","""<p>R is strict. If one value is missing, the average is <code>NA</code> too. That is R asking you: did you notice? <code>na.rm = TRUE</code> means “yes, leave them out”.</p>""",
"""penguins <- read.csv("penguins.csv")

mean(penguins$body_mass_g)
mean(penguins$body_mass_g, na.rm = TRUE)
colSums(is.na(penguins))""","r/penguins.csv","How many penguins have no recorded <code>sex</code>? Store it in <code>unknown</code>.",
"penguins <- read.csv(\"penguins.csv\")\n\nunknown <- \nunknown","unknown == 11","penguins <- read.csv(\"penguins.csv\")\n\nunknown <- sum(is.na(penguins$sex))\nunknown"),
("Make a new column","""<p>Use <code>$</code> and a new name to add a column.</p>""",
"""penguins <- read.csv("penguins.csv")

penguins$mass_kg <- penguins$body_mass_g / 1000
penguins$bill_ratio <- penguins$bill_length_mm / penguins$bill_depth_mm

head(penguins[, c("species", "mass_kg", "bill_ratio")])""","r/penguins.csv","Add a column <code>flipper_cm</code>: the flipper length in centimetres.",
"penguins <- read.csv(\"penguins.csv\")\n\n# add the column here\n\nhead(penguins)","isTRUE(all.equal(penguins$flipper_cm, penguins$flipper_length_mm / 10))","penguins <- read.csv(\"penguins.csv\")\n\npenguins$flipper_cm <- penguins$flipper_length_mm / 10\n\nhead(penguins)"),
("Group and summarise","""<p>Read the squiggle <code>~</code> as “by”. This line says: average body mass <b>by</b> species.</p>""",
"""penguins <- read.csv("penguins.csv")

aggregate(body_mass_g ~ species, data = penguins, FUN = mean)
aggregate(body_mass_g ~ species + sex, data = penguins, FUN = mean)""","r/penguins.csv","Find the <b>median</b> flipper length by species. Store the table in <code>typical</code>.",
"penguins <- read.csv(\"penguins.csv\")\n\ntypical <- \ntypical","nrow(typical) == 3 && typical[typical$species == 'Gentoo', 2] == 216","penguins <- read.csv(\"penguins.csv\")\n\ntypical <- aggregate(flipper_length_mm ~ species, data = penguins, FUN = median)\ntypical"),
("Draw it","""<p>R can draw with one line. A <b>box plot</b> compares groups: the thick line is the middle penguin, and the box holds the middle half.</p>""",
"""penguins <- read.csv("penguins.csv")

boxplot(body_mass_g ~ species, data = penguins,
        col = c("#ffd9b0", "#bfe8da", "#c8d9ff"),
        main = "Gentoo penguins are heavier",
        xlab = "", ylab = "Body mass (grams)")""","r/penguins.csv","Draw flipper length against body mass as dots, one dot per penguin. Store the number of dots that could be drawn in <code>dots</code>.",
"penguins <- read.csv(\"penguins.csv\")\n\nplot(penguins$flipper_length_mm, penguins$body_mass_g,\n     pch = 19, col = \"#1257d6\")\n\ndots <- sum(complete.cases(penguins[, c(\"flipper_length_mm\", \"\")]))   # finish the name\ndots","dots == 342","penguins <- read.csv(\"penguins.csv\")\n\nplot(penguins$flipper_length_mm, penguins$body_mass_g,\n     pch = 19, col = \"#1257d6\")\n\ndots <- sum(complete.cases(penguins[, c(\"flipper_length_mm\", \"body_mass_g\")]))\ndots"),
("Data over time","""<p>A new dataset: the temperature of the whole Earth each year since 1850. Each value says how much warmer or cooler a year was than the 1961–1990 average.</p>""",
"""temp <- read.csv("global_temperature.csv")

plot(temp$year, temp$warming_c, type = "l", lwd = 2, col = "#c2410c",
     main = "The Earth is warming",
     xlab = "", ylab = "Degrees C above the 1961-1990 average")
abline(h = 0, lty = 2, col = "grey50")

tail(temp, 3)""","r/global_temperature.csv","Which year was the warmest? Store it in <code>warmest</code>. (<code>which.max()</code> gives the position of the biggest value.)",
"temp <- read.csv(\"global_temperature.csv\")\n\nwarmest <- \nwarmest","warmest == 2024","temp <- read.csv(\"global_temperature.csv\")\n\nwarmest <- temp$year[which.max(temp$warming_c)]\nwarmest"),
("Write your own tool","""<p>A <b>function</b> is a recipe with a name. This one takes a random spoon of penguins and returns the average mass. <code>replicate</code> repeats it 1,000 times.</p>""",
"""penguins <- read.csv("penguins.csv")
mass <- na.omit(penguins$body_mass_g)

spoon <- function(n) mean(sample(mass, n))

many <- replicate(1000, spoon(30))
hist(many, breaks = 25, col = "#c8d9ff", border = "white",
     main = "1,000 spoons of 30 penguins", xlab = "Average mass (grams)")
abline(v = mean(mass), lwd = 3, col = "#0b7d58")""","r/penguins.csv","Write a function <code>gap(x)</code> that returns the biggest value minus the smallest.",
"gap <- function(x) \n\ngap(c(4, 9, 2))","gap(c(4,9,2)) == 7 && gap(c(10,-5)) == 15","gap <- function(x) max(x) - min(x)\n\ngap(c(4, 9, 2))"),
("Mini project: a trap in the data","""<p>A whole question: <b>Do penguins with longer bills have shallower bills?</b></p><p>Look at all penguins together. The line goes <b>down</b>. Then look inside each species.</p>""",
"""p <- na.omit(read.csv("penguins.csv"))
colours <- c(Adelie = "#c9580a", Chinstrap = "#0b7d58", Gentoo = "#1257d6")

plot(p$bill_length_mm, p$bill_depth_mm, pch = 19, col = colours[p$species],
     xlab = "Bill length (mm)", ylab = "Bill depth (mm)")
abline(lm(bill_depth_mm ~ bill_length_mm, data = p), lwd = 2, lty = 2)
for (s in names(colours))
  abline(lm(bill_depth_mm ~ bill_length_mm, data = subset(p, species == s)),
         col = colours[s], lwd = 2)
legend("bottomleft", names(colours), col = colours, pch = 19, bty = "n")

cor(p$bill_length_mm, p$bill_depth_mm)""","r/penguins.csv","Find the correlation between bill length and depth for <b>Gentoo only</b>. Store it in <code>inside</code>. Is it positive or negative?",
"p <- na.omit(read.csv(\"penguins.csv\"))\ng <- subset(p, species == \"\")   # finish this\n\ninside <- cor(g$bill_length_mm, g$bill_depth_mm)\ninside","inside > 0.6 && inside < 0.7","p <- na.omit(read.csv(\"penguins.csv\"))\ng <- subset(p, species == \"Gentoo\")\n\ninside <- cor(g$bill_length_mm, g$bill_depth_mm)\ninside"),
]
def excel(rows):
    """rows: list of (country, continent, population m, renewable %, co2 per person). Table sits in A1:E13"""
    base={"A1":"Country","B1":"Continent","C1":"People (m)","D1":"Renewable %","E1":"CO₂ per person"}
    for i,r in enumerate(rows): 
        for c,v in zip("ABCDE",r): base[f"{c}{i+2}"]=v
    def L(extra,ask,cols="ABCDEFG",blank=()):
        c={**base,**extra}
        for b in blank: c[b]=None
        return dict(cols=list(cols),rows=list(range(1,14)),cells=c,ask=ask)
    a=lambda cell,answer,hint,**k: dict(cell=cell,answer=answer,hint=hint,**k)
    return [
    ("Cells and formulas","""<p>Every cell has an address: a column letter and a row number. A formula starts with <code>=</code>. Use addresses instead of typing numbers, so the answer updates when the data changes.</p>""","Yellow cell G2: multiply India's people (C2) by its CO₂ per person (E2). That is India's total, in million tonnes.",L({"F2":"India's total"},[a("G2","=C2*E2","Start with = then click C2, type *, click E2.")])),
    ("Add and average","""<p><code>SUM</code> adds a range. <code>AVERAGE</code> finds the mean. A range is written first cell, colon, last cell: <code>C2:C13</code>.</p>""","G2: total people. G3: average CO₂ per person of these 12 countries.",L({"F2":"Total people","F3":"Average CO₂"},[a("G2","=SUM(C2:C13)","=SUM( first cell : last cell )"),a("G3","=AVERAGE(E2:E13)","The CO₂ numbers are in column E.")])),
    ("Copy a formula down","""<p>When you copy a formula down, its addresses move too. A dollar sign locks one in place: <code>C$14</code> always stays on row 14. In Excel, press <b>F4</b> to add the dollar signs.</p>""","Column F: each country's share of the total in H2. Write F2, then write F3 the way Excel would copy it.",L({"F1":"Share","G2":"Total","H2":"=SUM(C2:C13)"},[a("F2","=C2/$H$2","Divide C2 by H2, and lock H2 with dollar signs: $H$2."),a("F3","=C3/$H$2","Only the unlocked address moves down one row.")],"ABCDEFGH")),
    ("Smallest, largest, missing","""<p><code>MIN</code> and <code>MAX</code> find the ends. <code>COUNTBLANK</code> finds holes. Always count the holes before you trust an average.</p>""","G2: the highest CO₂ per person. G3: how many renewable values are missing?",L({"F2":"Highest CO₂","F3":"Missing"},[a("G2","=MAX(E2:E13)","MAX works like SUM: give it a range."),a("G3","=COUNTBLANK(D2:D13)","COUNTBLANK counts empty cells. Look in column D.")],blank=("D7","D11"))),
    ("Count with a condition","""<p><code>COUNTIF(range, condition)</code> counts only the cells that fit. Text and comparisons go inside quotation marks: <code>"Asia"</code>, <code>"&gt;5"</code>.</p>""","G2: how many countries are in Asia? G3: how many emit more than 5 tonnes per person?",L({"F2":"In Asia","F3":"Above 5 t"},[a("G2",'=COUNTIF(B2:B13,"Asia")','=COUNTIF(the continents, "Asia")'),a("G3",'=COUNTIF(E2:E13,">5")','The condition is ">5", with the quotation marks.')])),
    ("Average with a condition","""<p><code>AVERAGEIF(where to look, condition, what to average)</code>. This is grouping: the first step of most analysis.</p>""","G2: average CO₂ per person in Africa. G3: the same for Asia.",L({"F2":"Africa","F3":"Asia"},[a("G2",'=AVERAGEIF(B2:B13,"Africa",E2:E13)',"Look in column B, average column E."),a("G3",'=AVERAGEIF(B2:B13,F3,E2:E13)',"You can point to F3 instead of typing the name.")])),
    ("Make a decision","""<p><code>IF(question, answer if true, answer if false)</code> writes a label for you.</p>""","F2: write <code>high</code> if India's renewable % is above 30, otherwise <code>low</code>. Then do F3 for China.",L({"F1":"Level"},[a("F2",'=IF(D2>30,"high","low")','=IF(D2>30, "high", "low")'),a("F3",'=IF(D3>30,"high","low")',"The same formula, one row lower.")],"ABCDEF")),
    ("Rank and top values","""<p><code>LARGE(range, 1)</code> is the biggest, <code>LARGE(range, 2)</code> the second biggest. <code>RANK</code> gives one value's position.</p>""","G2: the second highest renewable %. G3: Brazil's rank for renewable % (Brazil is in row 8).",L({"F2":"2nd highest","F3":"Brazil's rank"},[a("G2","=LARGE(D2:D13,2)","=LARGE(range, which place)"),a("G3","=RANK(D8,D2:D13)","=RANK(one cell, whole range)")])),
    ("Look something up","""<p><code>XLOOKUP(what, where to look, what to return)</code> finds a row and brings back a value. In older Excel, <code>INDEX</code> with <code>MATCH</code> does the same.</p>""","G2: the CO₂ per person of the country named in F2. G3: the same for F3, using INDEX and MATCH if you like.",L({"F2":"Japan","F3":"Kenya"},[a("G2","=XLOOKUP(F2,A2:A13,E2:E13)","Look for F2 in column A, return column E."),a("G3","=INDEX(E2:E13,MATCH(F3,A2:A13,0))","MATCH finds the position; INDEX fetches the value.")])),
    ("Mean or median?","""<p>One extreme value pulls the mean. The <code>MEDIAN</code>, the middle value, hardly moves.</p>""","G2: the mean of column C. G3: the median. See how far apart they are. India and China do that.",L({"F2":"Mean people","F3":"Median people"},[a("G2","=AVERAGE(C2:C13)","AVERAGE is Excel's name for the mean."),a("G3","=MEDIAN(C2:C13)","MEDIAN works like AVERAGE.")])),
    ("How spread out?","""<p><code>STDEV.S</code> measures the usual distance from the mean. A large number means the values differ a lot. You will meet it properly in Episode 3.</p>""","G2: the standard deviation of CO₂ per person. G3: divide it by the average, to see the spread compared with the mean.",L({"F2":"Spread","F3":"Spread ÷ mean"},[a("G2","=STDEV.S(E2:E13)","Give STDEV.S the range in column E."),a("G3","=G2/AVERAGE(E2:E13)","Use your answer in G2.")])),
    ("Mini project: a random spoon","""<p><code>RANDBETWEEN(1,12)</code> picks a random position, and <code>INDEX</code> fetches the country there. That is random sampling in a spreadsheet.</p><p>Every time you press Enter, the sheet draws again.</p>""","G2: pick a random country. G3: pick a random CO₂ value.",L({"F2":"Random country","F3":"Random CO₂"},[a("G2","=INDEX(A2:A13,RANDBETWEEN(1,12))","Put RANDBETWEEN inside INDEX.",random=True,must="RANDBETWEEN"),a("G3","=INDEX(E2:E13,RANDBETWEEN(1,12))","The same idea, on column E.",random=True,must="RANDBETWEEN")])),
    ]
EPISODES=[("Describing data",[("Population and sample","One spoon of soup can speak for the whole pot"),("Mean and median","Two honest averages that disagree"),("Variance and standard deviation","How spread out is normal?"),("Skew and outliers","When one value pulls everything")]),
("Chance",[("Probability","Why shared birthdays are so common"),("Bayes’ rule","What a positive test really means"),("Expected value","Is the bet worth it?"),("Binomial and Poisson","Counting successes and surprises"),("Normal distribution and z-scores","The bell curve and your place in it")]),
("From sample to truth",[("Law of large numbers","Why luck fades"),("Central limit theorem","The bell curve hiding in averages"),("Standard error and confidence intervals","Saying how sure you are"),("Is 30 really enough?","The most repeated rule, tested"),("Bootstrap","Pulling yourself up with your own data")]),
("Testing claims",[("p-values","How surprising is this, if nothing is going on?"),("t-tests and A/B tests","Did the change really work?"),("Errors and power","The two ways to be wrong")]),
("Learning from evidence",[("Maximum likelihood","The story that fits the data best"),("Bayesian updating","Changing your mind by the right amount")]),
("Relationships",[("Correlation is not causation","Moving together, for other reasons"),("Linear regression","The best line through the dots"),("Multiple regression","Holding other things still"),("Residuals","What the line missed")]),
("Prediction",[("Overfitting and cross-validation","Learning versus memorising"),("Ridge and lasso","Keeping a model humble"),("Logistic regression","Predicting yes or no"),("Classification metrics","When 99% right is useless"),("Poisson and generalised linear models","Predicting counts"),("Neural networks","How simple parts learn hard things")])]
