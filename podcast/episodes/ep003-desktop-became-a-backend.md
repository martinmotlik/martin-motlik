# Your Desktop Just Became a Backend: The Age of Connectors

*Insights Podcast, Episode 3 · Martin Motlík · 13 min*

Based on the article: https://martinmotlik.com/insights/desktop-became-a-backend/

## Chapters

- 0:00 Ten connections
- 0:40 Welcome
- 1:14 A week in browser tabs
- 2:51 BIM is the baseline
- 4:34 The engine under the desk
- 6:02 One window instead of five
- 7:20 The link is the feature
- 8:33 What stays on the desk
- 10:14 Used more, opened less
- 11:58 Connected, not replaced

## Transcript

### Ten connections [0:00]
**Martin** [0:00]: While I was writing this article, I counted the connections plugged into the AI assistant I work with every day.

**Martin** [0:07]: Mail, calendar and files. The design tool and the social scheduler. The voice studio you're listening to right now. A learning platform I help run, my own Mac, and a small server I wrote myself, so the assistant can open my IFC test model.

**Martin** [0:22]: That's more than ten. And I mostly work for Dlubal Software, where I use countless others, because connecting our software this way is exactly the path we're on right now.

**Martin** [0:33]: Not one of them is a new program. Each one is just a line between programs I already had.

### Welcome [0:40]
**Martin** [0:40]: Welcome back to Insights. I'm Martin Motlík, and I work where software meets structural engineering.

**Martin** [0:47]: This episode is a little different. There's no Sarah today, just me. That's because everything you'll hear comes from my own working week, not from a market survey.

**Martin** [0:57]: And I'm convinced of one thing. In AEC, BIM no longer sets a firm or a product apart. It's simply expected. What decides who's competitive now is connectivity.

**Martin** [1:08]: I also build my own model-review software, so you'll hear about that too. Let's take it apart.

### A week in browser tabs [1:14]
**Martin** [1:15]: Let me start with what my week actually looks like. Most of it happens in a browser, and the interesting part is what doesn't.

**Martin** [1:23]: In my browser tabs, I have web applications and platforms. Design files, the website I run, analytics, the AI assistant, the voice studio, and the 3D viewer of my own model-review prototype. And lately, thanks to my work for Dlubal Software, Dlubal CALC has become one of my main work tools.

**Martin** [1:47]: On the desktop, there's RFEM 6. It's a Windows program, so it lives on a second PC, right next to my Mac.

**Martin** [1:56]: The line between the two isn't old versus new. What stayed on the desktop creates geometry or computes results. What reviews, publishes or explains has moved into a browser tab. Creation stayed heavy, and conversation got light.

**Martin** [2:14]: For a long time, those two worlds didn't talk to each other. I was the connection. I'd export here, upload there, and copy a number from one window into another. I was the cable.

**Martin** [2:28]: That's what changed. Every day, I work in a lot of web applications, and behind some of them, a desktop program is doing the actual work. And the part I really enjoy is that I don't have to leave Claude. From that one environment, I control several applications at the same time, through MCP connectors.

### BIM is the baseline [2:51]
**Martin** [2:51]: So this is how I judge a program now. It's worth as much as what it can reach, and what can reach it.

**Martin** [2:59]: BIM has won. A model with data in it is simply where a project starts, the way a CAD drawing was twenty years ago. But that also means BIM no longer answers the question, "Why you?"

**Martin** [3:12]: And I'd go one step further. I don't think we should be bothering users with file-format conversions anymore. Converting formats is a given. Whether someone sends me an IFC file or something else, I just need to open it somewhere, ideally through a connector, right in the browser.

**Martin** [3:30]: The format question was interesting before AI. Today, when we can work with almost any file the way we want, I don't think formats matter much. What matters is having the right connectors, or building them. So let's focus on opening any file, quickly and well, in a web interface.

**Martin** [3:50]: What convinced me that connectivity matters most was my own prototype. I wrote a small MCP server for it, with six read-only tools. With it, ChatGPT and Gemini can list the elements in my test model, check it against information requirements, and compare two revisions. And the prototype didn't get a single new button. The program stayed what it was. It just became reachable.

**Martin** [4:16]: Vendors talk this way now too. Autodesk calls Revit a "Forma Connected Client." When the largest vendor in our industry describes its flagship desktop program by what it connects to, connectivity has become a product parameter, right next to solver speed and design standards.

### The engine under the desk [4:34]
**Martin** [4:34]: Which brings me back to that second PC next to my Mac. The browser is becoming the place where I ask, and the desktop program is becoming the place where the work gets done.

**Martin** [4:48]: RFEM still runs there, as it always did. What changed is how I reach it.

**Martin** [4:54]: As I said at the start, I mostly work for Dlubal Software, so take this example with that in mind. I use it because I work with the product, and its documentation is public.

**Martin** [5:06]: Dlubal CALC is an AI workspace for structural engineers, and it runs in the browser. When a request needs a real analysis, CALC hands it to the Dlubal Connector, a small helper program on the PC. The Connector passes it to RFEM 6 through the Dlubal API, the same interface you'd use from a Python script.

**Martin** [5:29]: RFEM has to be licensed and running on that computer, but it doesn't have to be reachable from the internet. So the solver I trust still does the work. I've just stopped clicking through it, step by step.

**Martin** [5:43]: And here's the part I like. The same workspace also opens as a panel inside RFEM. So the web app sits inside the desktop program, and the desktop program sits behind the web app.

**Martin** [5:56]: They're no longer two products. They're two ends of one connection.

### One window instead of five [6:02]
**Martin** [6:02]: What I value in CALC isn't the chat. It's that one environment connects things that used to live in five different windows. A design-standard question, a member check and the report all happen in one place. And every number tells you where it came from: the solver, a calculation skill, or the language model.

**Martin** [6:23]: For the figures in this article, I asked CALC about a steel hall that was open on my second PC. What's the maximum displacement under self-weight? The answer came back as 24.0 mm, and it named the RFEM results table the number came from.

**Martin** [6:38]: In RFEM itself, the color scale tops out at 0.944 in. That's the same value. It's the solver's number.

**Martin** [6:48]: I'm biased, and I'll say it anyway: in structural analysis, I see CALC as a pioneer. Dlubal opened RFEM 6 to AI assistants with an MCP server in January 2026, and CALC builds a whole working environment on top of that connection. The solver was always good. What's new is that it's connected.

**Martin** [7:10]: One thing doesn't change, though. Dlubal says it plainly about CALC reports: the final sign-off stays with you. And that's true for every tool in this episode.

### The link is the feature [7:20]
**Martin** [7:20]: I'm building my own browser application for IFC models, a prototype where I try out new features. And I do it for one simple reason: most people who need to review a model don't own the software it was made in.

**Martin** [7:35]: The 3D viewer was the hard part. Section planes, shading, fast picking in a large model. That used to be a reason to stay on the desktop. Today it runs in a browser tab.

**Martin** [7:46]: That work led me to three decisions.

**Martin** [7:49]: The first is that the link is the feature. In my MCP test, the answer ended with a link that opened the model with three doors highlighted. A link fits into an email, a chat message or an issue. A desktop file doesn't.

**Martin** [8:04]: The second is that authoring stays where it is. Nobody reviews my test model in the program it was built in. So the Revit plug-in I've scoped does just one thing: it publishes the model to the web.

**Martin** [8:16]: And the third is a connector rather than my own chatbot. Instead of building an AI panel into the prototype, I'm considering a connector, so people can bring the AI assistant their firm already pays for. That's less code for me, and less to learn for them.

### What stays on the desk [8:33]
**Martin** [8:33]: Now, not everything belongs in a browser tab. And the reasons are engineering reasons, not nostalgia.

**Martin** [8:41]: Heavy computation is the first. A large nonlinear analysis belongs on a workstation or a server, and the backend pattern keeps it there.

**Martin** [8:51]: Then there's offline work. A jobsite, or a client's closed network. Or the most ordinary case of all: I'm on a train, we go into a tunnel, the connection drops, and the web app drops with it. A browser tab without a connection is an empty one.

**Martin** [9:08]: Not all of us have Starlink everywhere yet. But the internet is reaching more and more places on the planet, and it's only moving forward. I think one day we won't even talk about web apps being unavailable.

**Martin** [9:22]: Reproducibility matters too. A desktop program has a version number I can write into a calculation report. A web app updates when the vendor decides. If a calculation is questioned in ten years, I want to know which version produced the number.

**Martin** [9:38]: And then there's data. Every connector is also a path for data. I want to know where project data travels and where it rests. It's the contracts that set the rules, not the vendor's landing page.

**Martin** [9:51]: In my own work, I haven't yet had a connector read something wrong or hand me a wrong result. The real work is in the setup: what exactly the connector may read, and where it can and can't reach. And I think we'll spend a lot of time on roles. When several colleagues use the same connectors, each of them should reach only what their role needs.

### Used more, opened less [10:14]
**Martin** [10:15]: So where is all this heading? My guess is that desktop programs will be used more than ever, and opened less.

**Martin** [10:22]: I think desktop development will focus, above all, on connectivity, because connectivity opens new ways to control and work with software. Not with a mouse and a keyboard inside the program, but in a web chat, for example, by voice. Once a program can be driven through an API or an MCP server, its window becomes the place for the hard cases and the final check.

**Martin** [10:46]: A small corner of my week already works like this. An agent runs on my Mac, reaches a platform through a connector, prepares a routine decision, and emails me a proposal. It only acts after I reply, "Approved."

**Martin** [11:00]: The web is moving the same way. On engineering-software websites, I work with location-based content almost every day. One URL shows different content to a visitor in Vancouver and to a visitor in Munich. An installed program learns your language and design standards from a settings dialog. A connected one can know your market before the first click.

**Martin** [11:22]: So I see three futures for a desktop program, and none of them is extinction. It becomes an engine behind a web or AI front end, a connected client synced with a cloud platform, or a specialist tool, offline and heavy. Only in that last case is the program's own interface still the product.

**Martin** [11:41]: For engineers, that means the skill that ages best isn't knowing where a button is. It's knowing what to ask the program, and whether its answer is right.

**Martin** [11:51]: And there's one question I can't answer yet. When an agent runs my licensed program all night, who is the user?

### Connected, not replaced [11:58]
**Martin** [11:59]: If I had to put this whole episode into one line, it would be this. BIM is the baseline. Connectivity is what separates tools and teams now. The browser is where the connections meet, and the desktop program is the engine they reach.

**Martin** [12:15]: I don't miss installers, and I don't miss being the cable between two programs. But I do want the solvers I trust to keep existing, and I'm glad they're getting connected instead of replaced.

**Martin** [12:27]: In a few years, asking which of your programs are desktop and which are web will sound like asking which of your files are on the C: drive.

**Martin** [12:35]: The full article, with the screenshots, is on martinmotlik.com, under Insights. And if you see it differently, I'd like to hear it. I'm on LinkedIn, and I'm always happy to compare notes.

**Martin** [12:47]: Thanks for listening, and Merry Christmas. See you in the next one.
