# Database flashcards

Keep cards inside the concept note they came from. Treat them as short viva questions: answer from memory, then reveal the answer.

## Set up reviews in Obsidian

1. Open Settings → Community plugins → Browse.
2. Find **Spaced Repetition** by Stephen Mwangi, install it, and enable it.
3. Add a deck tag such as `#flashcards/databases/transactions` to the concept note.
4. Add cards using the formats below.
5. Use Cmd+P on Mac and run **Review Flashcards from all notes** (or the corresponding command on your tablet).
6. Rate your actual recall honestly so the plugin can schedule the next review.

The plugin is not installed by this guide. Enable it on each device where you want reviews; sync notes and review metadata before switching devices.

## Starter cards — copy into your concept notes

Single-line cards use `Question::Answer`. Copy this block into a normal note, outside a code fence:

```text
#flashcards/databases/fundamentals

What does a unique constraint prevent?::Duplicate values in the constrained column or column combination, subject to the engine's null semantics.

Why can an extra index slow down writes?::Inserts, updates, and deletes may need to maintain that index as well as the table.

What is a dirty read?::Reading a change made by another transaction before that change commits.

Why can a successful write be missing from a read replica?::Replication may be asynchronous, so the replica can lag behind the writer.

Is Neo4j a time-series database?::No. It is a graph database for storing and traversing relationships.
```

For a scenario, use a multiline card with `?` on its own line:

```text
#flashcards/databases/transactions

Two customers both check that a seat is free before inserting a booking. Is that check enough?
?
No. Both checks can succeed. Enforce the one-active-booking-per-seat invariant atomically with an appropriate constraint and transaction design.
```

The examples stay in code fences here so the guide is not a review deck. Blank lines separate cards. Choose one deck tag per note to start.

## A small routine

- After practising a topic, write 3–5 cards about the important reasoning or mistakes.
- Ask one question per card; keep the answer short and specific.
- Include “why” and scenario questions, not just definitions or lists of commands.
- For engine-specific behaviour, name the engine/version or configuration in the question.
- Review due cards for 5–10 minutes regularly; attempt recall before revealing.
- If you repeatedly miss a card, split it or revisit the source explanation.
- Keep coding/query experiments alongside cards: recall does not replace practical skill.

- [ ] Enable Spaced Repetition and create a small first deck.
- [ ] Write five cards after a database exercise and complete a review session.
- [ ] Rewrite one unclear card and explain a concept without looking at the note.

Your syllabus checkbox means “learned and demonstrated”; scheduled reviews help keep that knowledge available later.

[Plugin documentation and card formats](https://stephenmwangi.com/obsidian-spaced-repetition/).

Back: [[databases/syllabus|Database learning]].
