# Examples

These were written by hand to show the behavior the skill aims for. Your AI's wording will differ. Only the prompt and any questions are shown; in the default mode the AI goes on to do the work unless it has to stop and ask.

## A correction, and a detail to leave out

**Said:**
> ok so um I need an email to my landlord, the heater's been broken since like Tuesday, no Monday, Monday, and uh I already called him twice and he said he'd come and he didn't, I don't want to sound mean but like it has to get fixed this week, oh and maybe mention my kid's been sick, actually no leave that out

**Prompt:**
```
Write an email to my landlord asking him to fix my heater this week. It has been broken since Monday. I have called him twice, and he said he would come but didn't.

Be firm that it has to be fixed this week, without sounding mean. Keep it short [guess: length].
```

The final day wins, and the sick child is gone because the speaker took it back.

## The real goal comes last

**Said:**
> so I want a website for my moms bakery, like it should have the menu and, um, pictures, and people can order, well not order order, like they can send a message to order, and it should feel cozy, uh she has the prices in a jason file I think, oh and it'd be cool if it had a spanish version, maybe, the main thing is she's losing customers to the place across the street because nobody can find her hours

**Prompt:**
```
Build a website for my mom's bakery. She is losing customers to a competitor across the street because nobody can find her hours, so the hours must be the easiest thing to find.

Requirements:
- Opening hours, prominent on the site
- The menu with prices (I think the prices are in a JSON file)
- Pictures
- A way for customers to send a message to order, not online ordering
- A cozy feel

Optional: a Spanish version.
```

**Quick questions**
1. What are the bakery's name and hours?
2. Where should order messages go: email, text or WhatsApp?
3. Can you share the price file and any photos?

## A small ask stays small

A message this short normally gets a plain answer. This is what you get if you ask for a fix.

**Said:**
> hey uh can you like explain that thing with the interest, the compound one, but like simple

**Prompt:**
```
Explain compound interest in simple terms.
```

## Another language

**Said:**
> necesito que me ayudes con un plan para estudiar, eh, tengo examen de biología el viernes, no, el jueves, y pues no entiendo nada de la fotosíntesis

**Prompt:**
```
Hazme un plan de estudio para mi examen de biología del jueves. No entiendo nada de la fotosíntesis, así que dale prioridad a ese tema.
```

**Preguntas rápidas**
1. ¿Qué otros temas entran en el examen?
2. ¿Cuánto tiempo puedes estudiar cada día?
