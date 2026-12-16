# FAQ

**Is this a tracker?**
No. Keep your tracker. The board reads it and shows it to the owner in a form they can act on in seconds.

**Why only one owner?**
A team of agents needs one person who ranks the work and makes the calls. Two owners means two inboxes and agents waiting on whoever answers first.

**Why is red so rare?**
If everything is red, nothing is. Red means "owner, you, now", and the page should rarely show more than three red things. Everything else is amber (at risk) or neutral.

**Why only 2 questions per initiative?**
The owner should see what blocks the most work first, without scrolling. The rest are one tap away on the initiative's page.

**Why can I not answer from the board yet?**
Answers move work. An answer must come from the owner and nobody else, so answering waits for signed answers (phase 2). Until then each card says where to answer.

**What is a "seat"?**
One agent's working slot: a PM, a builder, a reviewer. Seats show as avatars with a status dot.

**What are "keys"?**
The model API keys or plans your agents use. The Keys tile shows how much of each is used this week and whether it will run out before it resets.

**Does it work with Jira, Linear, GitHub Projects?**
Yes, through your adapter. The renderers take plain dicts; map whatever your tracker returns onto the shapes in [DATA-MODEL.md](DATA-MODEL.md).

**Can I change the look completely?**
Yes. Write a theme file. See [THEMING.md](THEMING.md). The only thing you cannot change is what the status colours mean.

**Does it need a server or a database?**
No. It renders a static page. History is two JSONL files.

**Which Python?**
3.9 or later, standard library only.

**Can I use it for a human team?**
Nothing stops you. The standard is written for agents and one owner, so some words (seats, keys) will read oddly.
