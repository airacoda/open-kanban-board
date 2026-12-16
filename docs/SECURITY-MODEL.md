# Security model

The board shows what a team is working on, what is blocked and what waits on the owner. Treat it as private.

## What the board is

- A static, read-only HTML page rendered from plain data. No server code ships with it.
- It sends nothing anywhere. There are no forms, no network calls and no third-party scripts, fonts or images.
- Every value is escaped (`kit["e"]`, normally `html.escape`) before it reaches the page.
- It never reads, prints or stores a credential. The Keys tile uses usage numbers a status line or usage check already writes.

## Who may see it

One owner. Serve it so only the owner can open it:

- Open the file locally, or
- Serve it on a private network or VPN you trust, bound to that interface, or
- Put it behind an authenticating reverse proxy (single sign-on, client certificates, or similar).

Do not publish it to the open internet. Search engines are asked not to index it (`<meta name="robots" content="noindex">`), but that is a request, not a control.

## Device lock

The owner mostly reads the board on a phone. The phone's own lock (passcode plus biometrics) is the first control: a locked phone shows nothing. Keep auto-lock short. If the board is installed to the home screen, it inherits the same lock.

## Owner-only answering

Only the owner answers questions. The agents ask; they never answer for the owner.

- **Phase 1 (this release): read only.** Cards show no Yes, No, Defer or text box. Each card says where to answer instead (`inbox_ref.ANSWER`, for example the owner's chat with the PM agent). Boards must not show buttons that look as if they send.
- **Phase 2 (planned): signed answers.** Answering from the board, with:
  - every answer signed with a passkey (WebAuthn with user verification) on the owner's own device, so a stolen session cannot answer;
  - an append-only, signed ledger of every answer;
  - a dispatcher with no model in the loop that delivers the owner's exact words to the asking agent.
  Phase 2 is a design, not code. Nothing in this repo implements it yet.

## Data you put in

- Keep secrets out of card titles, question text and notes. The board will display whatever you give it.
- History files hold numbers and timestamps only. Keep them beside the board, not in a public folder.
- Use invented data in screenshots and bug reports.

## Reporting a vulnerability

See [../SECURITY.md](../SECURITY.md). Report privately through GitHub's private vulnerability reporting.
