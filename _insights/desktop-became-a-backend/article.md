# Your desktop just became a backend: the age of connectors

Dec 20, 2026 · @Martin

While writing this article, I counted the connections attached to the AI assistant I work with every day. Mail, calendar and files. The design tool. The social scheduler. The voice studio. A learning platform I help run. My own Mac. And a small server I wrote myself, which lets the assistant open my IFC test model. More than ten.

None of them is a new program. Each one is a line between programs I already used. That is the change I want to describe.

I'm convinced we live in the age of connectors. In AEC, BIM is no longer what sets a firm or a product apart. It is assumed. What decides competitiveness now is connectivity.

I work on websites and content for engineering software, mostly for Dlubal Software, and I build my own model-review software for IFC models. This article is built from that work, not from a market survey.

## My working week already runs in tabs

Most of my working week happens in a browser, and the exceptions are the interesting part.

In tabs: the design files, the content management system of the website I run, the analytics, the AI assistant, the voice studio where the podcast for this article is produced, and the 3D viewer of my own model-review prototype.

On the desktop: RFEM, which is a Windows program, so it lives on a second PC next to my Mac. And the modeling program where I built my test building.

The line between the two groups is not old versus new. The programs that stayed on the desktop create geometry or compute results. Everything that reviews, publishes, coordinates or explains has moved into a tab. Creation stayed heavy. Conversation went light.

For a long time, those two worlds did not talk to each other. I was the connection: export here, upload there, copy a number from one window into another. That is the part that changed.

## BIM is the baseline. Connectivity is the parameter.

A program is now worth as much as what it can reach, and what can reach it.

BIM has won. A model with data in it is the normal starting point of a project, the way a CAD drawing was twenty years ago. So it no longer answers the question "why you?" What separates tools and teams today is what the model, the solver and the documents can talk to.

Three things I saw in my own work this year convinced me.

The first was my own prototype, which got an outlet, not a feature. I wrote a small MCP server for my model-review software: six read-only tools. Since then, ChatGPT and Gemini can list the elements in my test model, check it against information requirements and compare two revisions. I described that test in [A power outlet for AI](https://martinmotlik.com/insights/mcp-power-outlet-for-ai/). The prototype itself did not get a single new button.

Then it checked my own article. While I was writing about that test, the numbers in the draft were verified against the model through the same six tools. One count I had expected turned out differently in the real model, and the text was corrected before it went out.

And on a learning platform I work on for a client, a webinar page now starts as a conversation. New content no longer begins in an admin form there. I describe it, a connector carries it into the platform as a draft, and a person publishes it.

In each case the program stayed what it was. It became reachable. I now judge software the way I would judge a new colleague: not only by what it can do alone, but by how well it works with everyone else.

Vendors have started to describe their products the same way. Autodesk now calls Revit a "Forma Connected Client": a desktop product "deeply integrated with the Forma industry cloud." [1] When the largest vendor in our industry describes its flagship desktop program by what it connects to, connectivity has become a product parameter, alongside solver speed and supported design standards.

## The desktop did not die. It became a backend.

The browser is becoming the place where I ask, and the desktop program is becoming the place where the work gets done.

My second PC is the best illustration I have. RFEM runs there, as it always did. What changed is how I reach it.

Dlubal Software is my main client, so read this example with that in mind. I use it because I work with the product, and its documentation is public.

Dlubal CALC is an AI workspace for structural engineers that runs in the browser. When a request needs a real analysis, it goes through three steps. CALC hands it to the Dlubal Connector, a small helper program on the PC. The Connector passes it to RFEM 6 through the Dlubal API, the interface you would also use from a Python script. RFEM has to be installed, licensed and running on that computer, but it does not have to be reachable from the internet. [2] The solver I trust does the work. I just stopped clicking through it for every step.

*\[Figure 2: Browser, Connector, RFEM. Where I ask, the bridge, where the work is done.\]*

The same workspace also opens as a panel inside RFEM. [2] So the web app sits inside the desktop program, and the desktop program sits behind the web app. They are no longer two products. They are two ends of one connection.

## Dlubal CALC: one environment that connects the rest

What I value in CALC is not the chat. It is that one environment connects things that used to live in five windows.

A design-standard question, a member check, a review of an RFEM model and the report all happen in one place. Through the Connector, the same conversation reaches RFEM 6, RSECTION and the Geo Zone Tool. It reads IFC, DXF and STEP files, and PDF drawings. And every number says where it came from: the solver, a calculation skill or the language model. [3]

I record product demos of CALC for Dlubal, so I have watched this many times. A structural drawing goes in, and a model appears in RFEM. A cross-section from a manufacturer's catalog sheet becomes a section in the model. A model that fails with an instability gets diagnosed in the conversation.

*\[Figure 3: Dlubal CALC and RFEM 6 side by side in one of my recordings.\]*

For the figures in this article, I asked CALC about a steel hall that was open on my second PC: what is the maximum displacement under self-weight? The answer came back as 24.0 mm, and it named the RFEM results table the number came from. In RFEM itself, the color scale tops out at 0.944 in. That is the same value. It is the solver's number.

I'm biased, and I'll say it anyway: in structural analysis, I see CALC as a pioneer. Dlubal opened RFEM 6 to AI assistants with an MCP server in January 2026. [4] CALC puts a complete working environment on top of that connection. The solver was always good. What is new is that it is connected.

One thing does not change. Dlubal says about CALC reports that "the final sign-off stays with you." [3] That holds for every tool in this article.

## What building my own tools taught me

I build for the browser because most people who need to review a model do not own the software it was made in.

I have two browser tools for IFC models: IFC Verify, a public checker, and the model-review prototype. The 3D viewer was the hard part. Section planes, ambient shading and a spatial index that keeps element picking fast in a large model: all of that used to be a reason to stay on the desktop. Today it runs in a tab.

Three decisions from that work belong in this article.

The first is that the link is the feature. In the MCP test, the answer ended with a link that opened the model with three doors highlighted. A link fits into an email, a chat message or an issue. A desktop file does not.

*\[Figure 4: The link from the MCP test opens the model with the three doors highlighted.\]*

The second is that authoring stays where it is. My test model was built in a desktop modeling program, and nobody reviews it there. The Revit plug-in I have scoped does one thing: it publishes the model to the web.

The third is choosing a connector over a chatbot of my own. I started with an AI panel inside the prototype. I'm now weighing a different route: offer a connector and let people bring the AI assistant their firm already pays for. It is less code for me and less to learn for them.

My daily web work adds one more lesson. For engineering-software websites, I work with location-based content almost every day: one URL, different content for a visitor in Vancouver and a visitor in Munich. An installed program learns your language and design standards from a settings dialog. A connected one can know your market before the first click.

## What I would not move yet

Not everything belongs in a tab, and the reasons are engineering reasons, not nostalgia.

The first is heavy computation. A large nonlinear analysis belongs on a workstation or a server, and the backend pattern keeps it there. The second is offline work: a jobsite, a train, a client's closed network. A tab without a connection is an empty tab.

Then there is reproducibility. A desktop program has a version number I can write into a calculation report. A web application updates when the vendor decides. For a structural calculation that may be questioned in ten years, I want to know which version produced the number, and whether I can still run it.

And there is data. Every connector is also a path for data. Know where project data travels and where it rests. Your contracts set the rules, not the vendor's landing page.

## The next user of desktop software is not a person

My guess is that desktop programs will be used more than ever, and opened less.

Once a program can be driven through an API or an MCP server, its window stops being the only way in. A web workspace can drive it. A script can. An AI agent can. The window with the ribbon and hundreds of icons becomes the place for the hard cases and the final check, not for every routine step.

A small corner of my week already works this way. An agent runs on my Mac, reaches a platform through a connector, prepares a routine decision and emails me a proposal. It acts only after I reply "Approved."

I see three futures for a desktop program, and none of them is extinction. It can become the engine that runs behind a web or AI front end, today on my desk, later perhaps on a server. It can become a connected client that stays the place for detailed work and syncs with a cloud platform. Or it stays a specialist tool: offline, heavy, used by the few experts who need every option.

Only in that last case is the program's own interface still the product. For vendors, that means the API, the documentation and the tool descriptions deserve the care that toolbars used to get. For engineers, it means the skill that ages best is not knowing where a button is. It is knowing what to ask the program, and whether its answer is right.

There is one question I can't answer yet. When an agent runs my licensed program all night, who is the user?

> **Key takeaway.** BIM is the baseline. Connectivity is what separates tools and teams now. The browser is where the connections meet, and the desktop program is the engine they reach.

My own view: I don't miss installers, and I don't miss being the cable between two programs. I do want the solvers I trust to keep existing, and I'm glad they are getting connected instead of replaced. In a few years, asking which of your programs are "desktop" and which are "web" will sound like asking which of your files are on the C: drive.

If you want to see it for yourself, you can try [Dlubal CALC](https://calc.dlubal.com/) in your browser. With the Dlubal Connector and RFEM 6 on your own PC, you can follow the same path as the steel hall in this article: the question in a tab, the number from the solver.

Prefer to listen? This article has a companion episode of the Insights podcast.

## Sources

1. [What Autodesk Forma announced at AU 2026](https://www.autodesk.com/blogs/design-with-forma/what-autodesk-forma-announced-au-2026/) · Autodesk, October 2026
2. [Connection between Dlubal CALC and RFEM 6](https://www.dlubal.com/en/support-and-learning/support/faq/005856) · Dlubal Software, August 2026
3. [Dlubal CALC overview](https://www.dlubal.com/en/products/calc/calc-overview) · Dlubal Software, accessed December 2026
4. [Integration of RFEM 6 into AI applications via MCP server](https://www.dlubal.com/en/support-and-learning/support/knowledge-base/002032) · Dlubal Software, accessed December 2026
