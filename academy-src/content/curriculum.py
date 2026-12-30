"""The curriculum: 9 schools, 90 episodes, 15 pathways. One line per episode:
id | title | the question it answers | level 1-5 | needs these episodes | topics of the brief it covers | book numbers | episodes of the original course that belong to it"""
SCHOOLS={
"m":("mathematics","Mathematics and Mathematical Thinking","Learn to be certain, and to know exactly what you are certain about."),
"s":("statistics","Statistics and Probability","Reason when you cannot be certain. Builds on the 29 films of the original course."),
"r":("research","Scientific Research and Causal Inference","From a vague curiosity to a claim that survives criticism."),
"c":("computing","Computer Science and Scientific Programming","Make a machine do the work, and be able to prove that it did."),
"d":("data-science","Data Science and Machine Learning","Models that predict, and honest ways to find out whether they do."),
"a":("ai","Artificial Intelligence and AI Research","Open the box: from one neuron to a language model."),
"e":("data-engineering","Data Engineering and AI Systems","What has to be true underneath so that everything above keeps working."),
"p":("applied","Applied Scientific Research","Walk into a field you do not know and ask something worth asking."),
"t":("scientific-mind","The Scientific Mind","How good scientists think, and how they fool themselves."),
}
LEVELS={1:"Beginner",2:"Intermediate",3:"Advanced",4:"Graduate",5:"Research frontier"}
_E="""
m1|Logic: what follows from what|Can a true statement follow from a false one?|1||Mathematical logic|3|
m2|Proof: how to be certain|How can one page settle infinitely many cases?|1|m1|Mathematical reasoning and proofs|3,5|
m3|Sets, functions and relations|What is a function, if it is not a formula?|1|m1|Sets, functions and relations|3,1|
m4|Discrete mathematics|How do you count what is too many to list?|2|m2,m3|Discrete mathematics|31,6|7
m5|Vectors and matrices: moving space|What does a table of numbers do to a picture?|1|m3|Vectors and matrices;Linear transformations|2,1|
m6|Eigenvectors: the directions that survive|A matrix turns almost every arrow. Which ones does it leave alone?|2|m5|Eigenvalues and eigenvectors|2,1|
m7|Singular value decomposition|How much of a picture can you throw away before anyone notices?|3|m6|Singular value decomposition|2,1|
m8|Calculus of one variable|How fast is something changing at a single instant?|1|m3|Single-variable calculus|1|
m9|Calculus of many variables|Which way is downhill when there are a million directions?|2|m5,m8|Multivariable calculus;Mathematical foundations of machine learning|1|
m10|Differential equations and mathematical models|Can a rule about change tell you the future?|3|m6,m8|Differential equations;Numerical methods;Mathematical modeling|41|
m11|Optimization|When can you be sure that the best answer you found is the best there is?|3|m9|Optimization;Convex optimization|4,1|25
m12|Information, entropy and KL divergence|How surprised should you be, measured in bits?|3|s2,m8|Information theory;Entropy;KL divergence|1,22|
s1|Looking before testing|What do ten minutes of looking save you?|1||Descriptive statistics;Exploratory data analysis|36,37,43|1,2,3,4
s2|Probability and Bayes’ theorem|How should one new fact change your mind?|1|m3|Probability theory;Conditional probability;Bayes’ theorem|6,7|5,6
s3|Random variables and distributions|Why do so many different things have the same shape?|2|s2,m8|Random variables;Probability distributions;Expectation, variance and covariance|6,8|7,8,9
s4|Large numbers and the bell curve|Why does chance become predictable in bulk?|2|s3|Law of large numbers;Central limit theorem;Statistical uncertainty|6,8|10,11,13
s5|Sampling and estimation|How can a thousand people speak for a country?|2|s4|Sampling theory;Statistical estimation;Confidence intervals|7,8|1,12,14
s6|Maximum likelihood|Which world would make this data least surprising?|3|s3,m9|Maximum likelihood estimation|8,7|18
s7|Hypothesis tests, power and many tests|If you test twenty useless ideas, how many will look useful?|2|s5|Hypothesis testing;Statistical power;Multiple testing;Nonparametric statistics|8,7,11|15,16,17
s8|Regression, one family|What do a price, a yes or no and a count have in common?|3|s6,m5|Linear regression;Logistic regression;Generalized linear models|20,7|21,22,23,26,28
s9|Bias, variance and regularization|When is a wrong model better than a right one?|3|s8,m11|Bias-variance trade-off;Regularization;Multivariate statistics|21,20,11|24,25
s10|Bayesian modelling and Monte Carlo|How do you compute an answer that has no formula?|4|s6,s2|Bayesian inference;Hierarchical models;Monte Carlo methods;Markov chain Monte Carlo|9,10,11|19
s11|Missing data and survival|What can you learn from people whose story you do not know to the end?|4|s8|Missing data;Survival analysis|40,10|
s12|Data in time and space|What changes when neighbours resemble each other?|4|s8|Time-series statistics;Spatial statistics|39,41|
r1|How science works, and which problems matter|What makes a question scientific, and what makes it worth years of your life?|1||Scientific methodology;Identifying meaningful research problems|12,44|1
r2|From curiosity to a hypothesis|How do you turn a wonder into something you can be wrong about?|1|r1|Research question formulation;Research gaps;Hypothesis formulation|12|
r3|Reviewing what is known|Forty studies disagree. What do we know?|3|r2,s7|Literature reviews;Systematic reviews;Meta-analysis|12|
r4|Observational design and measurement|What can you learn without changing anything?|2|r2,s1|Research design;Observational studies;Sampling and measurement;Measurement error|13,12|1,20
r5|Experiments|Why does a coin toss beat an expert’s judgement?|2|r4,s7|Experimental studies;Randomized controlled trials|17,13|16,17
r6|Potential outcomes|What would have happened to the same person otherwise?|3|r5,s2|Counterfactual reasoning;Potential outcomes;Causal identification|13,15,16|20
r7|Causal graphs: when controlling makes things worse|Can holding one more thing constant turn a right answer into a wrong one?|3|r4,s8|Causal directed acyclic graphs;Confounding;Selection bias|14,13,15|20,22
r8|Matching and propensity scores|Can you build a fair comparison out of unfair data?|4|r6,r7|Matching;Propensity scores|13,15|26
r9|Accidents that work like experiments|When does the world toss the coin for you?|4|r7|Instrumental variables;Regression discontinuity|16,15|
r10|Before, after and elsewhere|What would this state have looked like without the law?|4|r6,s8|Difference-in-differences;Synthetic controls|15,16|
r11|Robust, reproducible, ethical|How would you try to destroy your own result?|3|r7|Sensitivity analysis;Robustness checks;Research reproducibility;Research ethics|13,48|
r12|Writing, review and funding|Why do good results die in bad papers?|2|r2|Scientific writing;Peer review;Academic publishing;Grant proposals|18,19,12|
c1|Thinking in steps, with Python|How do you explain a task to something that understands nothing?|1||Computational thinking;Programming fundamentals;Python|32,36|
c2|One analysis, six tools|Does the answer depend on the software?|2|c1,s1|R;Excel;Stata;SPSS;Julia|37|
c3|SQL and reshaping data|How do you ask a question of a hundred million rows?|1|c1|SQL;Data manipulation|38,36|
c4|Data structures, algorithms and cost|Why does one program finish in a second and its twin in a century?|2|c1,m4|Data structures;Algorithms;Computational complexity|31|
c5|Building with objects and functions|How do you write code that someone can change next year?|3|c4|Object-oriented programming;Functional programming;Software architecture|32|
c6|Numbers inside a machine|Why is 0.1 + 0.2 not 0.3, and when does it matter?|3|c4,m5|Scientific computing;Numerical computing|2,36|
c7|Showing data honestly|What makes a chart true?|1|s1|Data visualization|43,37|4
c8|The scientist’s workbench|Can a stranger repeat your work in five minutes?|1|c1|Git and GitHub;Linux;Command-line tools;Reproducible computational environments|37|
c9|Code you can trust|How do you know that your program is right?|2|c8|APIs;Software testing;Debugging|32|
c10|Speed: C++, parallel work and measurement|Where does the time really go?|4|c4,c6|C and C++;Parallel programming;Performance optimization|31|
d1|The whole path of a data project|Why do most models never help anyone?|1|s1,c1|End-to-end data science workflows;Data collection|35,36|
d2|Cleaning and exploring|How do you repair data without inventing it?|1|d1|Data cleaning;Exploratory analysis|36,37|4
d3|Features and leaks|Why did the perfect model fail on Monday?|2|d2|Feature engineering;Data leakage|35,20|24
d4|Learning from examples|Why should yesterday’s data say anything about tomorrow?|3|d3,s9|Supervised learning;Regression;Classification;Statistical learning theory|24,20|21,26
d5|Trees, forests and boosting|How can many weak guesses make a strong one?|3|d4|Decision trees;Random forests;Gradient boosting|21,20|
d6|Support vector machines|What is the widest street between two groups?|4|d4,m11|Support vector machines|21,4|
d7|Finding groups and strangers|Are the clusters in the data, or in the method?|3|d2,m5|Unsupervised learning;Clustering;Semi-supervised learning;Anomaly detection|21,20|
d8|Fewer dimensions|Can a hundred columns be a shadow of three?|3|m6,s9|Principal component analysis;Dimensionality reduction|20,21|
d9|Choosing a model honestly|How do you pick a winner without fooling yourself?|3|d4|Cross-validation;Hyperparameter optimization;Model selection|21,20|24
d10|Is it right, and does it know when it is not?|When a model says 80%, is it right 80% of the time?|3|d9,s2|Model evaluation;Model calibration;Uncertainty quantification;Probabilistic machine learning|22,23|27
d11|Forecasts and recommendations|What will happen next, and what will you like next?|3|d9,s12|Time-series forecasting;Recommendation systems|39,35|
d12|When models meet the world|Who is harmed when a good average hides a bad case?|4|d10|Explainable AI;Algorithmic fairness;Distribution shifts;Advanced model diagnostics|35,23|
a1|Reasoning machines|Can a search through possibilities be called thinking?|2|c4,m1|Foundations and history of AI;Search algorithms;Knowledge representation;Automated reasoning|25|
a2|How a network learns|How does a mistake at the end find its cause at the beginning?|3|m9,d4|Neural networks;Gradient descent;Backpropagation;Activation functions|26,27|29
a3|How machines see|What does a network look at before it says “cat”?|3|a2|Convolutional neural networks;Computer vision|27,26|
a4|Turning language into numbers|Where does the word “bank” live?|3|a2,m5|Recurrent neural networks;Tokenization;Embeddings;Natural language processing|28,27|
a5|Attention: how a word decides where to look|In “Maya bathed the dog because it was muddy”, how does a machine find out what “it” is?|3|a4,m5|Attention mechanisms;Transformers|27,28|
a6|Building a language model|What happens if you only ever learn to guess the next word?|4|a5,m12|Large language models;Language model training from scratch;Pretraining|28,30|
a7|Making models fit|Can you teach a giant something new by changing one number in a hundred?|4|a6,m7|Fine-tuning;LoRA;Model quantization;Efficient AI architectures|28,30|
a8|Models that look things up and act|What changes when a model can use tools?|4|a6|Intelligent agents;Retrieval-augmented generation;Agentic AI;Multimodal AI|30,25|
a9|Learning by trying, creating from noise|How do you make a picture out of static?|5|a2,s10|Reinforcement learning;Generative models;Diffusion models|29,23|
a10|Can we trust it? Evaluation, interpretability, safety|How would you find out that a model is wrong in a way nobody expects?|5|a6,r11|AI evaluation;Hallucinations;Interpretability;AI safety;AI alignment;Reproducing AI research|30,25|
e1|Tables that do not contradict themselves|Why should every fact be stored exactly once?|2|c3|Relational databases;Data modeling|38,33|
e2|Inside a database|How does it find one row in a billion?|3|e1,c4|NoSQL databases;Database internals|33|
e3|Warehouses, lakes and lakehouses|Where should a company keep everything it knows?|3|e1|Data warehouses;Data lakes;Lakehouse architectures|34,33|
e4|Pipelines|What happens at 3 a.m. when step four of nine fails?|3|e3,c9|ETL and ELT;Data pipelines;Workflow orchestration|34|
e5|One job, a thousand machines|How do you count words in more text than fits on any computer?|4|e2|Batch processing;Apache Spark;Distributed systems|33,34|
e6|Data that never stops|How do you take an average of something that has no end?|4|e5|Stream processing;Kafka|33,34|
e7|Data people can rely on|Who is allowed to see what, and who notices when it is wrong?|3|e4|Data quality;Data governance;Data security;Privacy|34|
e8|Services, containers, cloud|“It works on my machine.” How do you ship the machine?|3|c9|Cloud computing;Docker;Kubernetes;Backend engineering;API development|34|
e9|Designing for failure|How do you build something reliable from parts that break?|4|e8,e5|System design;Scalability;Reliability;Observability;Cost-efficient infrastructure|33|
e10|Models in production|What keeps a model right after the launch party?|4|e9,d12|MLOps;LLMOps;Model serving;Production AI systems|35,30|
p1|Climate, environment and energy|How do we know the warming is ours?|3|s12,r7|Sustainability;Climate science;Environmental science;Energy systems|41|
p2|Health and disease|Did the treatment work, or did the patients differ?|3|r7,s11|Healthcare;Epidemiology;Biostatistics|13,40|
p3|Bioinformatics|What can twenty thousand genes tell you about one patient?|4|d8,s7|Bioinformatics|11|
p4|Economics, policy, finance and business|Did the policy cause the change, or did it only arrive at the same time?|3|r10|Economics;Econometrics;Public policy;Finance;Business analytics|16,42|
p5|Maps, land and food|What do you see from orbit that a farmer does not, and the other way round?|3|s12|Geospatial science;Agriculture|41|
p6|People and schools|Can you measure what matters about a person?|3|r6|Social science;Education|16,12|
t1|Starting from the ground|Which of your assumptions did you never choose?|1||First-principles reasoning;Intellectual curiosity;Problem formulation|5,44|
t2|Doubt as a tool|How do you doubt well, without doubting everything?|1||Scientific skepticism;Critical thinking;Logical fallacies;Evaluating scientific claims|48|20
t3|How we fool ourselves|Why are clever people so good at defending mistakes?|1|t2|Cognitive biases;Evidence-based reasoning;Intellectual independence|49,48|2,6
t4|How knowledge changes|What would have to happen for you to give up your favourite theory?|2|t2|Falsifiability;Scientific paradigms;Scientific discovery|46,45,47|
t5|Having ideas worth testing|Where do new questions come from?|2|t1|Scientific creativity;Interdisciplinary thinking;Choosing important problems|44,47|
t6|Explaining, leading, answering for it|Who has to live with what you discover?|2|t4|Communicating complex ideas;Research leadership;Responsible scientific innovation|18,44|
"""
def _p(l):
    a=[x.strip() for x in l.split("|")]
    return dict(id=a[0],school=a[0][0],n=int(a[0][1:]),t=a[1],q=a[2],lv=int(a[3]),pre=[x for x in a[4].split(",") if x],topics=a[5].split(";"),books=[int(x) for x in a[6].split(",")],orig=[int(x) for x in a[7].split(",") if x])
EPISODES=[_p(l) for l in _E.strip().split("\n")]
WRITTEN={"m6":"eigenvectors","r7":"causal-graphs","a5":"attention","s11":"survival","c3":"sql","d7":"clustering","e2":"database","p2":"health","t3":"fool-ourselves","m7":"svd","s10":"monte-carlo","r10":"before-after","c6":"machine-numbers","d5":"forests","a4":"embeddings","e7":"privacy","p1":"climate","t4":"theories","s8":"regression",
 "m1":"logic","m2":"proof","m3":"functions","m4":"counting","m5":"matrices","m8":"calculus","s1":"looking","s2":"bayes","c1":"steps","t1":"ground","s3":"shapes","m9":"downhill","r1":"science","t2":"doubt","d1":"project","s4":"bell","r2":"hypothesis","d2":"cleaning","t5":"ideas","e1":"once","s5":"sample","r4":"watching","d3":"leaks","c7":"charts","m11":"optimum","s7":"chance","r5":"envelope","c8":"workbench","d4":"examples","m12":"surprise","s6":"likelihood","r6":"counterfactual","c9":"testing","d9":"winner","a2":"backprop","s9":"shrinkage","r8":"twins","c4":"growth","d10":"seventy","a1":"search","m10":"sharks","s12":"nile","r9":"pipes","d6":"street","d8":"shadows","r3":"studies","a3":"window","d11":"forecasts","d12":"world","a6":"next-word","r11":"robust","a7":"adapt","a9":"trying","c10":"speed","p6":"people","a8":"tools","a10":"trust","e5":"cluster","e6":"stream","p5":"land","c2":"software","e3":"storage","e8":"containers","p4":"policy","t6":"answering","r12":"writing","c5":"objects","e4":"pipelines","e9":"failure","p3":"genes","e10":"production"}   # episodes whose lesson exists. Everything else is shown as planned.
for e in EPISODES: e["status"]="lesson" if e["id"] in WRITTEN else "planned"; e["slug"]=WRITTEN.get(e["id"])
# name | for whom | milestones | project | research direction | episodes in order
_W="""
beginner|Complete beginner|You have not done mathematics or code for years, or never.|Read a chart critically; run a first program; explain Bayes’ theorem with people instead of symbols|Describe one open dataset that matters to you, with three honest charts|What is measured badly in your own surroundings?|t1,s1,m1,c1,s2,c7,d1,t2
research-scientist|Research scientist|You want to run studies that hold.|State a question you could be wrong about; draw the causal graph; attack your own result|One complete observational study with a sensitivity analysis|Which accepted finding in your field rests on a weak comparison?|r1,r2,s5,s7,r4,r5,r6,r7,r11,r12
data-analyst|Data analyst|You answer questions for people who decide.|Clean a messy table; query it; choose the right chart; say how sure you are|A decision memo from open data, with its weak points on the first page|Which number does your organisation trust without a reason?|s1,c1,c3,d2,c7,s5,s7,s8,t2
data-scientist|Data scientist|You build models and defend them.|Fit, validate, calibrate and explain a model; notice a leak|A prediction with honest validation and a calibration plot|Where does a simple model beat a complex one, and why?|c1,s2,s5,m5,s8,d2,d3,d4,d9,d10,d12
data-engineer|Data engineer|You keep data flowing and correct.|Model a database; build a pipeline that recovers; watch it run|A daily pipeline from a public source with tests on the data|How can data quality be measured before anyone complains?|c1,c3,c8,c9,e1,e2,e3,e4,e7,e5,e6,e9
ml-engineer|Machine learning engineer|You bring models into use.|Train and compare models without leaks; serve one; notice when it drifts|A model behind an interface, with alarms for drift|How early can a drift be noticed without new labels?|c4,c9,m9,d3,d4,d5,d9,d10,a2,e8,e10
ai-engineer|AI engineer|You build products on large models.|Explain attention; evaluate an answer; build retrieval that cites|An assistant that answers only from given sources, and is tested on it|How do you test a system that never gives the same answer twice?|c9,a2,a4,a5,a6,a8,a7,a10,e8,e10
ai-researcher|AI researcher|You want to find out something new about learning machines.|Derive backpropagation; train a small model from scratch; repeat a published result|One reproduction of a paper, including what did not work|Which popular explanation of these models has never been tested?|m5,m6,m9,m11,m12,s6,a2,a4,a5,a6,a9,r11,a10
statistician|Statistician|You want the reasons behind the methods.|Derive an estimator; check its behaviour by simulation; fit a hierarchical model|A simulation study that compares two estimators|Which common method fails quietly in small samples?|m2,m9,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12
computational-scientist|Computational scientist|You simulate what cannot be tried.|Solve a differential equation; bound its error; make it fast|A simulation of a real system, checked against data|How large is the error that nobody reports?|m5,m6,m8,m9,m10,c4,c6,c8,c10
sustainability|Sustainability researcher|You work on climate, energy, land or water.|Handle time and space; separate trend from noise; judge a causal claim|A study of one environmental question with open data|Which policy effect is claimed but not identified?|s1,s5,s8,s12,r4,r7,r10,p1,p5
healthcare|Healthcare researcher|You work with patients, or with their data.|Read a trial; handle censored data; see a collider|A reanalysis of a public health dataset|Which bedside rule has never met a fair comparison?|s2,s5,s7,r5,r6,r7,s11,r3,p2,p3
economics|Economics and public policy researcher|You ask whether policies work.|Name the comparison; choose a design; test its assumptions|One policy evaluation with a placebo test|Which natural experiment has nobody used?|s5,s8,r4,r6,r7,r9,r10,r11,p4
graduate|Graduate student|You have a thesis to write.|Find a gap; choose a method; write it so that it is read|A thesis chapter, reproducible from raw data to figure|What would your examiner attack first?|t1,r1,r2,s5,s7,r3,s8,r4,r7,c8,r11,r12
phd|PhD preparation|You want to live with one question for years.|Choose a problem; know its literature; reproduce one of its results|A replication and a two-page research proposal|What would change if you were right?|t5,r1,r2,r3,m2,s6,r6,r7,r11,r12,t4,t6
"""
def _w(l):
    a=l.split("|"); return dict(id=a[0],t=a[1],who=a[2],miles=a[3].split("; "),project=a[4],direction=a[5],eps=a[6].split(","))
PATHWAYS=[_w(l) for l in _W.strip().split("\n")]
