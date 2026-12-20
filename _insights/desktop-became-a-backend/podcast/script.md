# Insights Podcast – Episode 03
## "Your desktop just became a backend: the age of connectors"

**Format:** Solo episode, one voice · U.S. English · about 13 minutes · about 11,316 characters in 10 scenes. Written for the ear: Martin tells it from his own working week, in full spoken sentences, with short signposts between chapters. This is a deliberate exception to the two-voice rule in `references/podcast.md`: the article is built from Martin's own working week, so he tells it himself. Sarah is not in this episode and is mentioned once, so regular listeners are not surprised. The episode informs: Martin's experience and his view of where desktop and web applications are heading. It gives listeners no tasks or homework.
**Speaker:**
- **MARTIN:** Martin's Professional Voice Clone, 100 % of the speaking time.

**Source article:** https://martinmotlik.com/insights/desktop-became-a-backend/ (text: `article.md`, Claude doc tab "Article", rev 13)

**Arc of the episode**
1. Ten connections on one AI assistant, and none of them is a new program.
2. The claim: BIM is the baseline, connectivity is the parameter.
3. Martin's week in browser tabs, how he used to be the cable between programs, and how he now controls several applications from one environment through MCP connectors.
4. His own prototype: a program that became reachable without a new button.
5. The desktop becomes a backend: Dlubal CALC in the browser, RFEM 6 on the second PC.
6. One environment instead of five windows, and the same value in the chat and in the solver.
7. What building his own browser tools taught him.
8. What should not move into a browser tab yet, and why the real work is the connector's setup and roles.
9. Where he thinks desktop and web development are heading: connectivity first, control by chat and voice, location-aware web content, programs used more and opened less.
10. His view in one line. No tasks for the listener: the episode informs.

**Chapters ↔ article sections** (for the `h2` map in `podcast/podcast.json`)

| Scene | Chapter | Article H2 id |
|---|---|---|
| 1 | Ten connections | (opening, before the first H2) |
| 2 | Welcome | (opening) |
| 3 | A week in browser tabs | `tabs` |
| 4 | BIM is the baseline | `connectivity` |
| 5 | The engine under the desk | `backend` |
| 6 | One window instead of five | `calc` |
| 7 | The link is the feature | `building` |
| 8 | What stays on the desk | `limits` |
| 9 | Used more, opened less | `agents` |
| 10 | Connected, not replaced | (close; the article's "Try this" section `three-columns` has no chapter: the episode informs, it gives listeners no tasks) |

**Moments that work alone** (20–30 s each, for the Instagram teasers; `podcast-ig-story` skill)
1. Scene 1, whole: more than ten connections, countless more at Dlubal, and none of them is a new program.
2. Scene 6, from "For the figures in this article" to "It's the solver's number.": 24.0 mm in the chat, 0.944 in on RFEM's scale, the same number.
3. Scene 9, from "My guess is" plus the last line: used more than ever, opened less, and "who is the user?"

---

## Production notes

**Voice**: MARTIN = Professional Voice Clone. No second voice.

**Model & settings**
- Text to Speech with the Professional Voice Clone (or Text to Dialogue with one speaker, if that sounds more natural in a test), Eleven v4 or the current best model. Compare Scene 3 in both before generating the rest.
- Stability a little below the middle, so one voice for thirteen minutes doesn't go flat. Similarity high.
- One scene = one request (every scene is under 2,000 characters). Generate 2–3 takes per scene and pick the best.
- Audio tags in [brackets] are deliberate and sparse. Don't add more.
- `scenes.json` next to this file is the same script in the request shape (made by `tools/insights/script-to-scenes.py`).

**Pronunciation (already spelled out in the script)**

| In the article | In the script |
|---|---|
| RFEM, RFEM 6 | Ar-fem, Ar-fem six (as Martin says it: "arfem six") |
| Dlubal CALC, CALC | Dlubal Calc, Calc (CALC in plain English, "calc") |
| Dlubal | Dlubal, as written (Martin says it plainly) |
| AEC | A-E-C |
| IFC | I-F-C |
| DXF | D-X-F |
| API | A-P-I |
| MCP | M-C-P |
| 24.0 mm | twenty-four millimeters |
| 0.944 in | zero point nine four four |
| January 2026 | January twenty twenty-six |
| C: drive | C drive |
| martinmotlik.com | martinmotlik dot com |
| Motlík | Check the first take. If wrong, try "MOT-leek". |

**Post-production**
- One short music sting between Scene 1 and Scene 2 (after "Each one is just a line between programs I already had.", the end of Scene 1). No music before Scene 1.
- Join the other scenes with 0.6–1.0 s gaps: a solo voice needs a little more air between chapters than a dialogue. Leave a short pause after "That's the same value." in Scene 6 and before the last question in Scene 9.
- Normalize to −16 LUFS (stereo), peak ≤ −1 dBFS, export MP3 44.1 kHz 128–192 kbps.
- Deliver: the MP3, and the transcript as `.md` (chapters `### Title [m:ss]`, lines `**Martin** [m:ss]: text`) and `.vtt` (`<v Martin>`), without audio tags and phonetic spellings. A clean transcript draft without timings is in `transcript-draft.md`.

**Disclosure**: in text only (show description and the episode's `disclosure` in `podcast/podcast.json`, draft in `episode.draft.json`). The AI-voice disclosure is not spoken. The client disclosure (Martin mostly works for Dlubal Software) is spoken in Scene 1 and recalled in Scene 5, right before Dlubal CALC is presented.

---

## Script

### Scene 1 · Ten connections
*613 characters*
**MARTIN:** While I was writing this article, I counted the connections plugged into the AI assistant I work with every day.

**MARTIN:** Mail, calendar and files. The design tool and the social scheduler. The voice studio you're listening to right now. A learning platform I help run, my own Mac, and a small server I wrote myself, so the assistant can open my I-F-C test model.

**MARTIN:** That's more than ten. And I mostly work for Dlubal Software, where I use countless others, because connecting our software this way is exactly the path we're on right now.

**MARTIN:** Not one of them is a new program. Each one is just a line between programs I already had.

---

### Scene 2 · Welcome
*528 characters*
**MARTIN:** [warmly] Welcome back to Insights. I'm Martin Motlík, and I work where software meets structural engineering.

**MARTIN:** This episode is a little different. There's no Sarah today, just me. That's because everything you'll hear comes from my own working week, not from a market survey.

**MARTIN:** And I'm convinced of one thing. In A-E-C, BIM no longer sets a firm or a product apart. It's simply expected. What decides who's competitive now is connectivity.

**MARTIN:** I also build my own model-review software, so you'll hear about that too. Let's take it apart.

---

### Scene 3 · A week in browser tabs
*1248 characters*
**MARTIN:** Let me start with what my week actually looks like. Most of it happens in a browser, and the interesting part is what doesn't.

**MARTIN:** In my browser tabs, I have web applications and platforms. Design files, the website I run, analytics, the AI assistant, the voice studio, and the 3D viewer of my own model-review prototype. And lately, thanks to my work for Dlubal Software, Dlubal Calc has become one of my main work tools.

**MARTIN:** On the desktop, there's Ar-fem six. It's a Windows program, so it lives on a second PC, right next to my Mac.

**MARTIN:** The line between the two isn't old versus new. What stayed on the desktop creates geometry or computes results. What reviews, publishes or explains has moved into a browser tab. Creation stayed heavy, and conversation got light.

**MARTIN:** For a long time, those two worlds didn't talk to each other. I was the connection. I'd export here, upload there, and copy a number from one window into another. [chuckles] I was the cable.

**MARTIN:** That's what changed. Every day, I work in a lot of web applications, and behind some of them, a desktop program is doing the actual work. And the part I really enjoy is that I don't have to leave Claude. From that one environment, I control several applications at the same time, through M-C-P connectors.

---

### Scene 4 · BIM is the baseline
*1500 characters*
**MARTIN:** So this is how I judge a program now. It's worth as much as what it can reach, and what can reach it.

**MARTIN:** BIM has won. A model with data in it is simply where a project starts, the way a CAD drawing was twenty years ago. But that also means BIM no longer answers the question, "Why you?"

**MARTIN:** And I'd go one step further. I don't think we should be bothering users with file-format conversions anymore. Converting formats is a given. Whether someone sends me an I-F-C file or something else, I just need to open it somewhere, ideally through a connector, right in the browser.

**MARTIN:** The format question was interesting before AI. Today, when we can work with almost any file the way we want, I don't think formats matter much. What matters is having the right connectors, or building them. So let's focus on opening any file, quickly and well, in a web interface.

**MARTIN:** What convinced me that connectivity matters most was my own prototype. I wrote a small M-C-P server for it, with six read-only tools. With it, ChatGPT and Gemini can list the elements in my test model, check it against information requirements, and compare two revisions. And the prototype didn't get a single new button. The program stayed what it was. It just became reachable.

**MARTIN:** Vendors talk this way now too. Autodesk calls Revit a "Forma Connected Client." When the largest vendor in our industry describes its flagship desktop program by what it connects to, connectivity has become a product parameter, right next to solver speed and design standards.

---

### Scene 5 · The engine under the desk
*1183 characters*
**MARTIN:** Which brings me back to that second PC next to my Mac. The browser is becoming the place where I ask, and the desktop program is becoming the place where the work gets done.

**MARTIN:** Ar-fem still runs there, as it always did. What changed is how I reach it.

**MARTIN:** As I said at the start, I mostly work for Dlubal Software, so take this example with that in mind. I use it because I work with the product, and its documentation is public.

**MARTIN:** Dlubal Calc is an AI workspace for structural engineers, and it runs in the browser. When a request needs a real analysis, Calc hands it to the Dlubal Connector, a small helper program on the PC. The Connector passes it to Ar-fem six through the Dlubal A-P-I, the same interface you'd use from a Python script.

**MARTIN:** Ar-fem has to be licensed and running on that computer, but it doesn't have to be reachable from the internet. So the solver I trust still does the work. I've just stopped clicking through it, step by step.

**MARTIN:** And here's the part I like. The same workspace also opens as a panel inside Ar-fem. So the web app sits inside the desktop program, and the desktop program sits behind the web app.

**MARTIN:** They're no longer two products. They're two ends of one connection.

---

### Scene 6 · One window instead of five
*1173 characters*
**MARTIN:** What I value in Calc isn't the chat. It's that one environment connects things that used to live in five different windows. A design-standard question, a member check and the report all happen in one place. And every number tells you where it came from: the solver, a calculation skill, or the language model.

**MARTIN:** For the figures in this article, I asked Calc about a steel hall that was open on my second PC. What's the maximum displacement under self-weight? The answer came back as twenty-four millimeters, and it named the Ar-fem results table the number came from.

**MARTIN:** In Ar-fem itself, the color scale tops out at zero point nine four four inches. [chuckles] That's the same value. It's the solver's number.

**MARTIN:** I'm biased, and I'll say it anyway: in structural analysis, I see Calc as a pioneer. Dlubal opened Ar-fem six to AI assistants with an M-C-P server in January twenty twenty-six, and Calc builds a whole working environment on top of that connection. The solver was always good. What's new is that it's connected.

**MARTIN:** One thing doesn't change, though. Dlubal says it plainly about Calc reports: the final sign-off stays with you. And that's true for every tool in this episode.

---

### Scene 7 · The link is the feature
*1090 characters*
**MARTIN:** I'm building my own browser application for I-F-C models, a prototype where I try out new features. And I do it for one simple reason: most people who need to review a model don't own the software it was made in.

**MARTIN:** The 3D viewer was the hard part. Section planes, shading, fast picking in a large model. That used to be a reason to stay on the desktop. Today it runs in a browser tab.

**MARTIN:** That work led me to three decisions.

**MARTIN:** The first is that the link is the feature. In my M-C-P test, the answer ended with a link that opened the model with three doors highlighted. A link fits into an email, a chat message or an issue. A desktop file doesn't.

**MARTIN:** The second is that authoring stays where it is. Nobody reviews my test model in the program it was built in. So the Revit plug-in I've scoped does just one thing: it publishes the model to the web.

**MARTIN:** And the third is a connector rather than my own chatbot. Instead of building an AI panel into the prototype, I'm considering a connector, so people can bring the AI assistant their firm already pays for. That's less code for me, and less to learn for them.

---

### Scene 8 · What stays on the desk
*1483 characters*
**MARTIN:** Now, not everything belongs in a browser tab. And the reasons are engineering reasons, not nostalgia.

**MARTIN:** Heavy computation is the first. A large nonlinear analysis belongs on a workstation or a server, and the backend pattern keeps it there.

**MARTIN:** Then there's offline work. A jobsite, or a client's closed network. Or the most ordinary case of all: I'm on a train, we go into a tunnel, the connection drops, and the web app drops with it. A browser tab without a connection is an empty one.

**MARTIN:** [chuckles] Not all of us have Starlink everywhere yet. But the internet is reaching more and more places on the planet, and it's only moving forward. I think one day we won't even talk about web apps being unavailable.

**MARTIN:** Reproducibility matters too. A desktop program has a version number I can write into a calculation report. A web app updates when the vendor decides. If a calculation is questioned in ten years, I want to know which version produced the number.

**MARTIN:** And then there's data. Every connector is also a path for data. I want to know where project data travels and where it rests. It's the contracts that set the rules, not the vendor's landing page.

**MARTIN:** In my own work, I haven't yet had a connector read something wrong or hand me a wrong result. The real work is in the setup: what exactly the connector may read, and where it can and can't reach. And I think we'll spend a lot of time on roles. When several colleagues use the same connectors, each of them should reach only what their role needs.

---

### Scene 9 · Used more, opened less
*1594 characters*
**MARTIN:** So where is all this heading? My guess is that desktop programs will be used more than ever, and opened less.

**MARTIN:** I think desktop development will focus, above all, on connectivity, because connectivity opens new ways to control and work with software. Not with a mouse and a keyboard inside the program, but in a web chat, for example, by voice. Once a program can be driven through an A-P-I or an M-C-P server, its window becomes the place for the hard cases and the final check.

**MARTIN:** A small corner of my week already works like this. An agent runs on my Mac, reaches a platform through a connector, prepares a routine decision, and emails me a proposal. It only acts after I reply, "Approved."

**MARTIN:** The web is moving the same way. On engineering-software websites, I work with location-based content almost every day. One URL shows different content to a visitor in Vancouver and to a visitor in Munich. An installed program learns your language and design standards from a settings dialog. A connected one can know your market before the first click.

**MARTIN:** So I see three futures for a desktop program, and none of them is extinction. It becomes an engine behind a web or AI front end, a connected client synced with a cloud platform, or a specialist tool, offline and heavy. Only in that last case is the program's own interface still the product.

**MARTIN:** For engineers, that means the skill that ages best isn't knowing where a button is. It's knowing what to ask the program, and whether its answer is right.

**MARTIN:** And there's one question I can't answer yet. When an agent runs my licensed program all night, who is the user?

---

### Scene 10 · Connected, not replaced
*838 characters*
**MARTIN:** If I had to put this whole episode into one line, it would be this. BIM is the baseline. Connectivity is what separates tools and teams now. The browser is where the connections meet, and the desktop program is the engine they reach.

**MARTIN:** [warmly] I don't miss installers, and I don't miss being the cable between two programs. But I do want the solvers I trust to keep existing, and I'm glad they're getting connected instead of replaced.

**MARTIN:** In a few years, asking which of your programs are desktop and which are web will sound like asking which of your files are on the C drive.

**MARTIN:** The full article, with the screenshots, is on martinmotlik dot com, under Insights. And if you see it differently, I'd like to hear it. I'm on LinkedIn, and I'm always happy to compare notes.

**MARTIN:** [warmly] Thanks for listening, and Merry Christmas. See you in the next one.
