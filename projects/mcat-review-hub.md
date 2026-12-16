[← Portfolio](../README.md)

# MCAT Review Hub

**Personal study app** · Mobile and desktop

After a practice exam, I wanted to keep track of two different things. Which questions had I reviewed, and which concepts could I still explain a few days later? I built MCAT Review Hub to keep those answers separate.

![The psychology and sociology flashcard dashboard showing a fresh deck of 1,088 cards with filters and a daily queue](../assets/mcat.png)

*The psychology and sociology deck starts with 1,088 cards. I can focus on one section, find a term, or start a daily review.*

## A study session

- **Start with a missed question.** Open the practice exam review and work through the related concept. The main library includes 62 lessons, from amino acid structure to social psychology.
- **Check recall.** Use the diagnostic to flag a guess or a topic that needs another pass. Filter the flashcards to review that section.
- **Plan the next session.** Rate each answer. The app tracks lesson mastery separately from the number of cards reviewed that day.

## How the first rating changes the schedule

| Rating on a new card | Next review |
| --- | --- |
| Again | Due immediately |
| Hard | In one day |
| Good | In three days |
| Easy | In seven days |

Later ratings adjust the interval using the card’s review history. JavaScript saves progress in the browser, and a TypeScript API syncs it across devices using Cloudflare D1.

The app is private. The screenshot shows a fresh session with no personal study history.

[← OpenSeq](openseq.md) · [Back to portfolio](../README.md)
