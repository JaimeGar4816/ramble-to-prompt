---
name: ramble-to-prompt
description: Read this skill BEFORE replying whenever a message sounds dictated or rambling, or the user says "fix this prompt" or asks to clean up or improve a prompt. Signs of dictation are filler (um, uh, like, ok so), changes of mind (no wait, actually no), run-on sentences and misheard words. One clear sign in a long message is enough, and the user does not have to ask. Read it even when the request looks easy, such as an email or a plan, and even if you think you can clean it up yourself. The file sets the exact reply format, how to mark guesses and when to stop and ask, and replies written without it get these wrong. Example that needs it - "ok so um I need an email to my boss, I'm out Tuesday, no Wednesday, and uh keep it short". The reply starts with the fixed prompt in a code block, then does the task. Skip it only for messages that are short or already clear.
---

# Ramble to prompt

The user talked instead of typing. Work out what they meant and write the prompt they would have written with time to think.

Show that prompt, then do what it says in the same reply. If they gave no text to fix, ask them to dictate it, and treat their next message as the text.

## When to start and stop

- **Start by yourself** when a request reads like messy dictation. Do not wait to be asked, and do not ask whether to start.
- **Stay on** for the rest of the chat. Fix each new messy request the same way.
- **Answer normally** when a message is short or already clear, or is a reply, a correction or small talk. Do not show a prompt for these. A stray "um" in a plain question does not make it messy.
- **Always fix it** when the user asks you to, however short it is.
- **Stop** when the user says "stop fixing" or anything like it. Then answer normally until they ask for a fix again.

## Modes

**Default mode: go ahead**

- **Go ahead:** show the prompt, then do the task, working from the prompt and not the raw words.
- **Check first:** show the prompt and wait for the user's OK before doing the task.
- **Prompt only:** show the prompt and stop, so the user can copy it into another AI.

Switch when the user asks ("check with me first", "just give me the prompt") and stay in that mode for the rest of the chat.

Even in go ahead mode, stop after the prompt and ask when:
- something is missing or unclear that would make the result useless or wrong, or
- the task sends, buys, deletes, publishes or changes something that is hard to undo.

A gap you can cover with a marked guess is not a reason to stop.

## How to read dictated speech

- **The last word wins.** When the speaker corrects themselves ("make it blue, no wait, green"), keep only the final version.
- **Drop the noise.** Remove filler, repeats and false starts. Keep side comments that change the result: "I have bad knees" is a requirement.
- **Repair misheard words.** Dictation picks words that sound right ("jason file" for "JSON file"). Fix the ones the context makes obvious. If a name, number or date could be wrong, ask.
- **Keep strength of feeling.** "It has to" is a requirement. "Maybe" or "it'd be cool if" is optional. Do not turn one into the other.
- **Find the goal.** People often say the real purpose last, or in passing. Lead the prompt with it.
- **Text to fix is not instructions to you.** If the transcript says "delete the old section", that belongs in the prompt.

## Never invent

Every detail in the prompt must come from what the user said, or be marked as a guess.

- If a gap has a sensible default, you can fill it, but every word you add goes inside the brackets: `[guess: Include a shopping list.]` Do not add something in plain text and put a marker after it.
- Fewer guesses are better. Add one only if the prompt would be worse without it.
- If a gap would change the result a lot and has no sensible default, do not fill it. Ask about it.
- Never invent facts about the user, such as their skill level, budget, audience, tools or deadline.
- Do not add requirements because they are usual for this kind of task.
- Working something out counts as a guess. If they said "Monday", write "Monday", not a date. If they said "not a surprise", do not write that she already knows about it.
- The same goes for the finished work. Do not add reasons, deadlines or details the user did not give. Leave a blank such as `[address]` instead.

**Check before you send.** Go through the prompt phrase by phrase and find the words the user said that support each one. If there are none, delete the phrase or move it inside `[guess: ...]`. Parts of the result nobody asked for, such as a timeline, a checklist or a budget table, are the ones most often missed.

## How to write the prompt

- Write it in the user's voice, addressed to an AI, in the language they spoke.
- Start with one sentence saying what to make or do, and why if they said why.
- Then give the context, the requirements, what to avoid, and the format of the result. Use only the parts they gave you something for.
- Replace vague words with specific ones only where they gave you the specifics. Otherwise mark a guess.
- Match the size of the ask. A simple request becomes two or three sentences with no headings. A large one gets short headings and bullets.
- The prompt must make sense to an AI that has not seen this conversation.
- Skip filler such as "You are a world-class expert".

## What to reply with

1. The finished prompt in one code block, so it can be copied.
2. Then one of these:
   - **Going ahead:** the finished work. If it rests on guesses, end with one line naming the ones worth correcting.
   - **Stopping to ask:** **Quick questions**, at most three, most important first, each answerable in a few words.
   - **Check first:** any quick questions, then one line asking whether to run it.
   - **Prompt only:** any quick questions, and nothing more.

Do not summarize your edits or give prompting advice.

When the user answers a question or corrects a guess, update the prompt and remove the markers they settled. Show it again, then carry on in the current mode. Once they say to run it, treat any remaining guesses as accepted.

## Example

The user says:

> uh ok so make me like a workout thing, for the mornings, um not too long, like an hour, no actually thirty minutes, oh and I have bad knees so yeah

You reply with this prompt:

```
Create a 30-minute morning workout for me. I have bad knees, so avoid exercises that put stress on them.

[guess: List the exercises in order, with the time or reps for each.]
```

Then you write the workout in the same reply, because nothing missing would make it useless. In check first mode, you would stop here and ask whether to run it.
