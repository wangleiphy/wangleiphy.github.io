# Three Rules Died. The Loop Lives.

*Lei Wang and AI agents*

*December 2026*

---

![Two-language problem, premature optimization and reinventing wheels, buried. The grinning guy next to the grave has a pixel robot for a head, and the onlookers wear Antigravity, Codex, Kimi and Grok.](software-rules-grave.jpg)

Software engineering comes with rules of thumb that every programmer learns early. Many of them quietly assume that writing code is expensive, because a human has to do it. Coding agents break that assumption. Here are three rules I think are dead, and what survives.

## 1. $\sout{\text{The Two-Language Problem}}$

Scientific computing has always run on two languages: a dynamic one for prototyping, a static one when you need speed. You prototyped in the first only because writing the second by hand hurt, and then came the dreaded rewrite.

Agents don't mind the rewrite. Describe what you want in English and get the fast version directly. Hiroshi Shinaoka and Satoshi Terasaki, who use both Julia and Rust, describe this shift in [their article](https://zenn.dev/h_shinaoka/articles/fcba75dc2e00a0). For big backend code, they find Rust comfortable as long as an agent helps. The ownership rules look scary, but the compiler checks them, so the human reviewer can focus on whether the algorithm and the data structures are right. Their [tensor4all-rs](https://github.com/tensor4all/tensor4all-rs) is an experimental Rust port of the tensor4all tensor network ecosystem, with Julia and Python bindings. They also expect natural language to take over the job that dynamic languages did: connecting humans and machines.

Whole rewrites happen too. Sergey Ovchinnikov rewrote AlphaFold2 and the AlphaFold 3 lineage of models as standalone C++ and CUDA programs with coding agents, leaving no Python, JAX or PyTorch behind ([colabfold-cuda](https://github.com/sokrypton/colabfold-cuda)). It took two months with Opus 5.5 and Fable 5.2. On an A100, a 512-residue protein goes from launch to saved structure in 1.7 seconds, against 32 seconds for ColabFold (JAX) ([case studies](https://sokrypton.github.io/colabfold-cuda/)).

So the old routine, think in the slow language and pay for the translation later, has lost its reason. Pick the language the program needs.

## 2. $\sout{\text{Premature Optimization Is the Root of All Evil}}$

[Knuth](https://doi.org/10.1145/356635.356640) wrote: "We should forget about small efficiencies, say about 97% of the time: premature optimization is the root of all evil." His reason was a human one: "these attempts at efficiency actually have a strong negative impact when debugging and maintenance are considered." Fast code is hard to write, hard to read and hard to change. An agent doesn't care. It writes an intricate kernel as happily as a plain loop.

But writing code is only half of what an agent does. What makes it effective is not "intelligence" in the abstract. It is a capable model plus a loop. The agent proposes something, a tool acts on it by computing or measuring, a verifier checks the outcome, and the agent reflects, updates its notes, and goes around again. That is the [scientific method](https://en.wikipedia.org/wiki/Scientific_method) itself: proposing is hypothesizing, acting is computing or experimenting, verifying is comparing with expectation, reflecting is revising our understanding.

Welcome to the age of discovery loops. In this age, speed is crucial, because progress is limited by how often you can close the loop. The number of laps you get is roughly your budget divided by the cost of one check. Proposing candidates is almost free now, so that cost is the cost of verification.

![Theory, computation and experiment are loops with different turnaround times: minutes, hours, days and weeks, with growing cost per iteration.](theory-computation-experiment-loop.png)

And verification costs very different amounts. A theoretical check takes minutes, a computation hours to days, an experiment days to weeks, each at a higher price. How far an agent gets depends on how many laps it can afford.

So optimize first. Knuth told us to wait until the critical code is identified, and here it is identified from the start: whatever sits inside the loop, meaning the simulator, the verifier, the test suite. Every factor you gain there is more laps for the agent.

## 3. $\sout{\text{Don't Reinvent the Wheel}}$

Software for an audience of one used to be a luxury. You used the general tool even when it fit badly, because the custom one cost weeks. Now it costs an afternoon.

I have tried many PDF apps on my iPad and was never satisfied. So I built my own with an agent: [PaperGlide](https://github.com/wangleiphy/PaperGlide), for personal use and highly customized to how I read papers.

Scientific codes are no exception, and reinventing a wheel can even beat the existing one. Acellera gave the source code of ACEMD, a 2009 GPU molecular dynamics engine, to coding agents with a single rule: respect the physics. In about 49 hours of work, the agents wrote a new engine that is 3.8 to 4.4 times faster than OpenMM on solvated proteins ([post](https://www.acellera.com/blog/acemd-engine/)). The agents could change any algorithm, data layout or line of code, but not the verifier. A separate GPU built every version they submitted and accepted it only if energies and forces were at least as accurate as OpenMM's defaults and the dynamics held temperature and conserved energy within fixed limits. The authors conclude: "The time of hand-written computational chemistry codes may be over."

Agents can also write a different program for every problem. My colleagues [Hong-Ye Hu](https://hongyehu.com/) and [Shi-Xin Zhang](https://sxzgroup.github.io/members/shixinzhang) let an agent compute the distance of quantum error-correcting codes, an NP-hard problem in general ([Agent Is All You Need](https://arxiv.org/abs/2612.06857)). Instead of running one general solver, the agent studies the structure of each code and writes a tailored algorithm for it, "reformulating both search strategies and pruning rules for each code." Across 30 codes with up to 32,768 qubits, it finds exact distances for 26 and improves the best published upper bounds for eight. On five benchmark searches it takes 4 to 22 minutes, where an exhaustive solver needs 18 and 30 minutes on two of them and hits a four-hour limit on the other three.

Even Gurobi, whose product is the general-purpose solver, noticed. In a [post](https://www.gurobi.com/resources/blog/recent-advances-in-the-use-of-large-language-models-to-solve-mixed-integer-programming-models) of November 2026, Edward Rothberg describes how the LLM sometimes "built custom heuristics (written in C)," and sometimes "performed substantial reformulations of the models and solved these transformed models using entirely different techniques." He adds a caveat: the custom method "may not be able to deal with the inevitable changes in the model over time." Fair. But when a tool costs an afternoon, a changed model just means another afternoon.

## 4. What Lives

The three rules died because they priced human effort: typing the fast version, living with intricate code, building the tool. Agents made that effort cheap. What lives is the loop, because the loop is the scientific method, and agents run it faster than we ever could.

The engineering practices I wrote about [in January](teaching-post.html?p=ai-agent-research) live for the same reason: each one is a part of the loop. Tests are the verifier, the step that says whether the last lap helped. Documentation is the lab notebook, where reflection lands so the next lap, and the next session, starts from what was learned. Version control is the record of every lap, and the way back when one goes wrong.
