# Overview

Open Kanban board is a standard, plus reference code, for the one page a human owner reads to run **a team of AI agents**.

## Who it is for

- One owner: the person who ranks the work and makes the calls. Only the owner answers questions.
- A team of agents: a project manager agent, builders, reviewers, testers. They do the work, ask questions, and report status.
- Anyone building that kind of setup who wants a board the owner can read in ten seconds on a phone.

## What the owner sees

| Screen | What it answers | Screenshot (light, dark) |
|---|---|---|
| Board | What needs me now? Is each initiative on track? Will we run out of model capacity? | [desktop](screens/board-paper-desktop.png), [dark](screens/board-midnight-desktop.png), [phone](screens/board-paper-phone.png), [phone dark](screens/board-midnight-phone.png) |
| Initiative page | Everything about one initiative: its questions, burndown, cards as columns, stalled work. | [desktop](screens/initiative-page-paper-desktop.png), [dark](screens/initiative-page-midnight-desktop.png), [phone](screens/initiative-page-paper-phone.png), [phone dark](screens/initiative-page-midnight-phone.png) |
| Keys page | Every model key: percent used, burn per hour, when it is full, the owner's ceilings, the week chart. | [desktop](screens/keys-page-paper-desktop.png), [dark](screens/keys-page-midnight-desktop.png), [phone](screens/keys-page-paper-phone.png), [phone dark](screens/keys-page-midnight-phone.png) |
| Initiatives row | The roadmap as tiles in rank order, with percent, burndown, seats and ETA. | [desktop](screens/initiatives-row-paper-desktop.png), [dark](screens/initiatives-row-midnight-desktop.png), [phone](screens/initiatives-row-paper-phone.png), [phone dark](screens/initiatives-row-midnight-phone.png) |

![Board, Paper theme](screens/board-paper-desktop.png)

![Initiative page, Midnight theme, phone](screens/initiative-page-midnight-phone.png)

## The ideas, in one list

1. **Initiatives are the inbox.** The owner's ranked roadmap is the list. Work and questions hang off it.
2. **Questions live under their initiative**, top 2 open, the rest one tap away.
3. **Do first** holds release and production questions above every rank.
4. **Focus pages**: one per initiative. Two levels only.
5. **A Keys tile** for model usage, red only when the owner must act before the reset.
6. **Owner-only answering.** Read only in phase 1; signed answers in phase 2.
7. **Red means one thing**: "owner, you, now".
8. **Skins are free.** Any look you want; the status meanings stay. See [THEMING.md](THEMING.md).

## What it is not

- Not a tracker. Your tracker (or a file, or GitHub) stays the record. The board reads it and presents it.
- Not a server or a SaaS. The reference code renders static HTML from plain data. You choose how to serve it.
- Not an agent framework. It does not run agents; it shows what they are doing.

## Next

[SETUP.md](SETUP.md) gets a board on screen from zero. [ARCHITECTURE.md](ARCHITECTURE.md) explains the parts.
