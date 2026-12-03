<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/method-dark.png">
  <img src="assets/method-light.png" alt="Leonardo Bornhäußer — from design into the technical solution. A funnel: the problem on the user's side, every option that could work, one design that fits the budget, built with the ticket as specification and one gate, running and operated. The first two steps open the space, the third closes it, the last two deliver.">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0009--0005--6464--5179-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0005-6464-5179)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24100702-1682D4?style=flat-square)](https://doi.org/10.5281/zenodo.24100702)
[![CV](https://img.shields.io/badge/CV-adminleo.github.io%2Fcv-24292F?style=flat-square&logo=github&logoColor=white)](https://adminleo.github.io/cv/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-leonardo--bornhaeusser-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/leonardo-bornhaeusser)
[![Creativate](https://img.shields.io/badge/creativate.tech-1f2328?style=flat-square&logo=googlechrome&logoColor=white)](https://creativate.tech)
[![Book a call](https://img.shields.io/badge/book-30%20minutes-1a7f37?style=flat-square&logo=googlecalendar&logoColor=white)](https://calendar.app.google/wKQLGVxpP1n67fZL6)

I came out of design and went into the technical solution. That is still the
job, and it is the only thing on this page that repeats: understand the problem
on the user's side, **open** up every answer that could work, **close** it down
to the one that can actually be built within the budget — and then lead the
building, and keep the thing running afterwards.

The instruments change with the project. Sometimes the space is opened with
interviews and a prototype, sometimes with a data set; sometimes it is closed by
an architecture decision, sometimes by replacing a model with fixed rules, and
once by killing two products and folding them into a third. The loop does not
change, and neither does who carries it: the person who opened the space is the
one who has to close it.

I am CTO at [Creativate Technologies](https://creativate.tech) in Berlin. We
build AI that can show where its answers come from, for people working in
finance, law and the public sector, where *"the model said so"* does not pass.

Most of that work is under NDA. This page is the part that can be shown, in the
order the loop runs: the products first, then small code you can run end to end,
then the method, then how it is steered and where it runs.

> **Short on time?** The product is [c:node](https://c-node.ai). The method is
> [grounded-ai-evals](https://github.com/adminleo/grounded-ai-evals), published
> with a DOI. The smallest complete example of how I work is
> [gans-data-pipeline](https://github.com/adminleo/gans-data-pipeline) — a
> pipeline that ran green every morning while writing nothing, and the two
> checks that would have caught it.

---

## 1 · Products I have owned

Each of these went from an idea to something people pay for or depend on. I was
responsible for what got built, how it was built, and whether it held up. Under
each one: what the open question was, and what closed it.

| | |
|---|---|
| **[c:node](https://c-node.ai)** · 2024 – now<br>founder, architect, lead | Software that answers questions out of a company's own knowledge and shows where every answer came from. Built from scratch. In 2026 I replaced the original single program (~258,000 lines) with separate services, each with one job, plus its own login and billing. Runs in the cloud or entirely on a customer's own servers.<br>*Opened: how do you prove an answer came from somewhere? Closed: every claim bound to a stored source, and a release gate that names what failed.*<br>Live: [c-node.ai](https://c-node.ai) · [try.c-node.ai](https://try.c-node.ai) · [graph.c-node.ai](https://graph.c-node.ai) |
| **[Zulano](https://www.zulano.io)** · 2026 – now<br>architecture and ontology | An assistant for public-sector applications and funding research. Behind it sit 34 million structured records, and a service that works out which authority is responsible.<br>*Opened: how much of this can a model do? Closed: the responsibility decision runs on fixed rules, because it has to come out the same every time; the model only drafts.*<br>Live: [zulano.io](https://www.zulano.io) · [app.zulano.io](https://app.zulano.io) |
| **LeadScout · Claudio · [AI&nbsp;Playbook](https://ai-playbook.creativate.tech)** · 2025 – 2026<br>founder, lead | Three products taken to paying customers: a lead engine for B2B sales, an assistant that turns a voice note into a task, and an AI readiness check in three languages that writes its own report and sells in two tiers. I owned positioning, pricing, and what the service does and does not promise.<br>*Opened: three small markets at once, deliberately. Closed: by folding all three into c:node once it was clear which one carried the value — the expensive part of steering is stopping.* |
| **[Gasvisor](https://gasvisor.eu)** · 2022 – 2024<br>product lead | CO₂ monitoring for industrial sites. Sensors report fill level, temperature and humidity; a dashboard predicts consumption and reorders before anyone runs out. Built around German safety rules and ESG reporting, and taken from a first version to enterprise customers.<br>*Opened: who notices that a site is about to run out? Closed: nobody has to — the forecast orders, and the safety rules are in the product rather than in a binder.* |
| **[CheckMe](https://checkme-app.com/en)** · 2023 – 2025<br>product lead | Breast cancer early detection for women in sub-Saharan Africa, where specialists are far away. Mobile and web, an AI companion, and ultrasound analysis that produces a report for a radiologist to review.<br>*Opened: what can be done when the specialist is three hundred kilometres away? Closed: the phone does the finding, a radiologist still signs the verdict.* |
| **Karla** · 2021 – 2022<br>proxy product owner | A platform of the German savings banks group for services beyond banking. Three savings banks held shares and each had its own requirements.<br>*Opened: three shareholders, three backlogs, one budget. Closed: one backlog, with the rejected options written down so the committee could decide once. A joint pitch to the board secured €500,000.* |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/career-dark.png">
  <img src="assets/career-light.png" alt="Four roles between 2019 and 2026: transformation and technology consultant, proxy product owner at Sparkassen-Finanzgruppe, co-founder and head of operations at Camsol, managing director and CTO at Creativate. They overlap because the next one started before the last one ended.">
</picture>

First technical lead in 2014. The full account is in the
[CV](https://adminleo.github.io/cv/).

---

## 2 · Public code, in the order data actually moves

The same loop, small enough to read in an afternoon. Six repositories, each
finishing one step and each ending in a number somebody could argue with. Read
in order they are one argument: getting data in is where the damage happens,
modelling is where the metric misleads you, and nothing is closed until somebody
can act on it.

### Collect it — and notice when nothing arrives

**[gans-data-pipeline](https://github.com/adminleo/gans-data-pipeline)** ·
Python, MySQL, Google Cloud

City facts, weather and arriving flights into a database, once a day. First on a
laptop, then the same code in the cloud. A
[live page](https://adminleo.github.io/gans-data-pipeline/) reads a published
snapshot, so the database needs no public route.

Two findings worth the repository. Wikipedia labels *population* in six
different ways across seven cities — look for one fixed label and four of the
seven quietly return nothing. And the pipeline reported success every morning
for weeks while one of its two sources wrote no rows at all, because the
schedule only reads the verdict and the failure was in the body. The fix is two
checks: count what arrived rather than what was attempted, and say which
database you are talking about before you conclude anything from it.

### Clean it — and know which damage cannot be repaired

**[eniac-discount-strategy](https://github.com/adminleo/eniac-discount-strategy)** ·
pandas

A broken retail dataset. The real question is not how to repair it but which
columns cannot be repaired at all, and saying so moves a headline number by a
factor of ten. Dividing every price by ten matched the undamaged rows almost
perfectly — and priced a MacBook Pro at €35,255.

### Model it — and check what the metric is really measuring

**[ames-house-prices](https://github.com/adminleo/ames-house-prices)** ·
Python, scikit-learn

Is this house expensive, and what is it worth? Saying "no" to every house is
right 85.1 % of the time and finds none of them, so the work is in choosing
metrics that survive that.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ames-errors-dark.png">
  <img src="assets/ames-errors-light.png" alt="Both error groups sit within $17,420 of the price cutoff that defines the label">
</picture>

Every mistake sits right next to the price line that defines the label. So it
works better to predict the price and apply the rule afterwards than to classify
directly: F1 0.843 against 0.813 over the same 20 folds, p = 0.0098.

**[moosic-playlists](https://github.com/adminleo/moosic-playlists)** ·
Python, scikit-learn

Can a clustering algorithm turn Spotify audio features into playlists? The
features carry real similarity — a song's nearest neighbours share its artist
19.5 times more often than chance. But the clusters describe how a track was
recorded, not how it sounds: of 92 titles recorded by two different artists,
only 23.9 % land in the same cluster. A plausible answer that measures the wrong
thing is the expensive kind.

### Decide with it — the part that is usually missing

**[eniac-magist-analysis](https://github.com/adminleo/eniac-magist-analysis)** ·
SQL, Tableau

Should a European retailer enter Brazil through a logistics partner? 99,441
orders, and an answer that contradicts the deal on the table: **sign, but not
this contract.** Enter with accessories rather than flagship hardware — only 202
of 3,095 sellers have ever handled that price class. Cut three years to twelve
or eighteen months, or keep three with a delivery promise and an exit clause
tied to it.

Every number links back to the query that produced it, and the repository says
plainly which question the data cannot answer — the one the deal turns on.

### Let someone ask it themselves

**[magist-ask](https://github.com/adminleo/magist-ask)** ·
Python, Gradio, SQLite

The same 99,441 orders, but you ask the questions in plain English. A model
writes the query and **the query is shown next to the answer**, because a number
on its own asks to be believed and a number with its working can be argued with.

### Foundations

**[sql-foundations](https://github.com/adminleo/sql-foundations)** — eighty-nine
queries, each one actually run against the database by a verifier rather than
only written down. ·
**[ab-testing](https://github.com/adminleo/ab-testing)** — a sample-size
calculator, mostly to make one thing obvious: halve the effect you want to
detect and you need four times the traffic.

---

## 3 · The method, published

**[grounded-ai-evals](https://github.com/adminleo/grounded-ai-evals)**
&nbsp;[![tests](https://img.shields.io/github/actions/workflow/status/adminleo/grounded-ai-evals/tests.yml?style=flat-square&label=tests)](https://github.com/adminleo/grounded-ai-evals/actions)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24100702-1682D4?style=flat-square)](https://doi.org/10.5281/zenodo.24100702)

How do you test a system whose job is to answer *with evidence*? The same
narrowing again, this time as four layers in a fixed order, because each layer
only means something once the one above it holds. The library measures all four
and produces a release gate: instead of averaging everything into a single
score, it names the checks that failed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/eval-gate-dark.png">
  <img src="assets/eval-gate-light.png" alt="The four layers narrowing to a release gate that blocks on three named checks while the system passes both baselines">
</picture>

The example shows why that matters. The system beats a plain model and ordinary
retrieval, and it is still blocked — by name, on three checks. An average would
have waved it through.

Also public:
**[governed-graph-growth](https://github.com/CreativateLabs/governed-graph-growth)**
&nbsp;[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24099664-1682D4?style=flat-square)](https://doi.org/10.5281/zenodo.24099664)
— a short note on how to let a knowledge graph grow without letting it rot. Two
more papers are in preparation; the artefacts land here first.

---

## 4 · How the closing is steered

Opening a solution space is cheap and most teams enjoy it. These are the rules
that get it closed again, and they are the same whether the team is three people
or thirty.

**The ticket is the specification.** It carries the acceptance criteria, and the
work is done when those are met, not when the code exists. Review, tests and the
release decision all read that one document.

**Refinement happens before planning, not inside it.** Most teams who say
sprints do not work for them are refining in the planning meeting.

**Decisions get written down** — including the option that was rejected and the
reason. A team's memory is what survives the people who were in the room, and a
space you closed once should stay closed.

**One confirmation gate before anything irreversible.** Deploys, deletions,
anything a customer sees. That gate is the bottom of the funnel: the gate is a
person, and a green pipeline is not an argument against it.

**The bar is agreed before the run.** A threshold set afterwards describes a
result; it does not test it. A check that was never measured counts as failed.

**Write down the question the data cannot answer.** It is usually the most
useful sentence in a report, and the one most often missing.

---

## 5 · Where it runs

Closing a design includes saying where it will live. I deploy it and then
operate it; the thing that breaks on a Sunday is mine.

- **AWS** — containers on EC2 behind an automatic-TLS proxy, S3 and CloudFront,
  Lambda, a container registry with lifecycle rules, DNS. Day to day over the
  command line, not the console.
- **Google Cloud** — scheduled functions talking to a managed database, secrets
  held properly rather than in the code. The public receipt is
  [gans-data-pipeline](https://github.com/adminleo/gans-data-pipeline), deploy
  and teardown scripts included.
- **On-premise and air-gapped** — one command installs the whole stack on a
  customer's own hardware, with the model running on their GPU, for buyers whose
  data cannot leave the building. One pilot ran on a German city's live data.

What I have not done, in case it saves someone a call: no managed Kubernetes in
production, and no Bedrock.

Working with: Python, TypeScript, SQL, FastAPI, Next.js, Docker, AWS, Google
Cloud. Eight, not eighty — the ones I would be happy to be tested on.

---

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.png">
  <img src="assets/contributions-light.png" alt="Contributions over the last twelve months, by month, public and private">
</picture>

Redrawn every day by
[a workflow in this repository](.github/workflows/contributions.yml), because a
third-party card cannot see private contributions — the API hands those to the
account that made them and to nobody else. Most of the work above is private, so
a card would have shown a flat line.

---

## Talk to me

If any of this is close to a problem you have:
**[book 30 minutes](https://calendar.app.google/wKQLGVxpP1n67fZL6)**. No deck,
no discovery questionnaire — bring the problem and we will see whether I am the
right person for it.

[CV](https://adminleo.github.io/cv/) ·
[creativate.tech](https://creativate.tech) ·
[c-node.ai](https://c-node.ai) ·
[LinkedIn](https://www.linkedin.com/in/leonardo-bornhaeusser) ·
[ORCID](https://orcid.org/0009-0005-6464-5179)
