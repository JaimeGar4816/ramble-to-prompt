# Ramble to Prompt

You ramble. Your AI gets a clear prompt.

Ramble to Prompt is a skill for Claude, ChatGPT, Gemini and other AIs. Turn on your AI's dictation, ramble, and press send. It replies with the prompt you meant, then does the work from that prompt. It keeps your final answer when you change your mind, marks anything it guessed, and stops to ask only when something important is missing.

**You say:**
> uh ok so make me like a workout thing, for the mornings, um not too long, like an hour, no actually thirty minutes, oh and I have bad knees so yeah

**You get:**
```
Create a 30-minute morning workout for me. I have bad knees, so avoid exercises that put stress on them.

List the exercises in order, with the time or reps for each [guess: format].
```
Then it writes the workout in the same reply.

[More examples](examples/README.md)

## Install

### Claude app

1. Open **Plugins** in the sidebar (or **Customize**, then **Plugins**).
2. Choose **Add marketplace** and paste `https://github.com/JaimeGar4816/ramble-to-prompt`
3. Install **ramble-to-prompt**.

If you don't see **Add marketplace**, download [ramble-to-prompt.zip](ramble-to-prompt.zip) and upload it as a skill. Code execution must be on in **Settings > Capabilities**.

### Claude Code

```
claude plugin marketplace add JaimeGar4816/ramble-to-prompt
claude plugin install ramble-to-prompt@ramble-to-prompt
```

### Gemini app

1. Download [SKILL.md](skills/ramble-to-prompt/SKILL.md).
2. Go to **Customize**, then **Skills**, then **Create**, then **Upload**, and pick the file.

### Gemini CLI

```
gemini skills install https://github.com/JaimeGar4816/ramble-to-prompt --path skills/ramble-to-prompt
```

### ChatGPT

On Business, Enterprise, Healthcare and Edu plans, download [ramble-to-prompt.zip](ramble-to-prompt.zip), then go to **Plugins**, **Skills**, **Add**, **Upload from your computer**. On other plans, use the copy and paste option below.

### Codex, Cursor and other coding agents

```
npx skills add JaimeGar4816/ramble-to-prompt
```

### Any other AI

Copy everything in [PROMPT.md](PROMPT.md) and send it as the first message of a chat. If your AI can open links, you can send this instead:

```
Read https://raw.githubusercontent.com/JaimeGar4816/ramble-to-prompt/main/PROMPT.md and follow it for this chat.
```

## Use it

Just talk. When your message sounds like messy dictation, the skill is meant to start by itself and stay on for the rest of the chat. Short, clear messages get a normal answer.

- **To stop it**, say "stop fixing".
- **To start it yourself**, say "fix this prompt" or pick it by name:

| Where | Type |
| --- | --- |
| Claude Code | `/ramble-to-prompt:ramble-to-prompt` |
| Gemini app | `/`, then choose `ramble-to-prompt` |
| ChatGPT | `@`, then choose `ramble-to-prompt` |
| Codex | `$ramble-to-prompt` |

Your raw message stays in the chat. The clean prompt appears in the reply, because a skill can't change your message before it sends.

### If it doesn't start by itself

Your AI decides when to use a skill, so it can miss a ramble. To make it more reliable, add this line to the personal or custom instructions in your AI's settings:

```
When my message sounds like rambling dictation, or I say "fix this prompt", always read the ramble-to-prompt skill before you answer, even if the request looks easy.
```

### Choose what happens next

| Mode | What it does | Say |
| --- | --- | --- |
| Go ahead (default) | Shows the prompt and does the work | "go ahead" |
| Check first | Shows the prompt and waits for your OK | "check with me first" |
| Prompt only | Shows the prompt for you to copy | "just give me the prompt" |

To change the default for good, edit the `Default mode` line in [SKILL.md](skills/ramble-to-prompt/SKILL.md) and install your copy.

## Change it

Edit [skills/ramble-to-prompt/SKILL.md](skills/ramble-to-prompt/SKILL.md), then run `python3 scripts/build.py` to update `PROMPT.md` and `ramble-to-prompt.zip`.

## License

[MIT](LICENSE)
