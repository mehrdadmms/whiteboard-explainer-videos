# Analogy Playbook — inventing the master analogy for a new topic

Explanations are carried by one master analogy per video (spoken 1:1 mapping, explicit entry and exit, a callback in the verdict) plus a handful of disposable one-line similes. This file is the method for producing that analogy for any topic.

## 1. Questions to ask before choosing

1. **What are the 3–5 components?** (actors, objects, steps). If you have more than 5, you have not finished extracting the core ideas.
2. **What is the flow?** Who hands what to whom, in what order? The vehicle must have the same shape of flow (queue, marketplace, relay, filter, ledger, contest).
3. **What is the failure mode the viewer should fear?** (fraud, delay, loss, overload, lying, running out of money). The vehicle must be able to show that failure with the same actors.
4. **What is the key number?** (a ratio, a fee, a threshold, a count). The vehicle must let you say that number naturally ("$100 in, $95 out").
5. **What does the viewer already do every week** that has the same shape? Groceries, ordering food, lending a friend money, school, a game, driving, insurance, a group chat.
6. **Can I say the mapping in one breath?** "The waiters are consensus, the cooks are execution, the menu is storage." If the sentence needs a paragraph, the vehicle is too far away.
7. **Does it survive the verdict?** You will call it back when judging the topic ("so it's more like a collectible card than gold"). If the callback would be silly, pick another vehicle.

## 2. Vehicle domains that work well

| domain | examples used | good for |
|---|---|---|
| Everyday commerce | store stock, busy fair with vendors and shoppers, auction, car insurance, mortgage lender, Venmo, a security deposit | markets, pricing, incentives, staking/bonds, fees, insurance |
| Machines and vehicles | car you drive without understanding, wheels on cars vs submarines, ships and a lighthouse, kitchen stove upgrade, hardware vs operating system | infrastructure, layers, upgrades, "fit for purpose" arguments |
| School, games, sport | middle-school gossip, rolling dice, winning the lottery, rare collectible cards, a football bet with a referee | probability, scarcity, propagation, arbitration, motivation |
| Household and social | a phone call to a friend, who you called before, a lying sibling, an old man paying kids for jokes, family who don't get along | record-keeping, trust, ordering of events, psychology |
| Food and restaurants | cooks, waiters, menu, head server, orders in a queue | pipelines, parallelism, throughput, bottlenecks |
| Civic and money history | cooking the books, eminent domain, a gold buy-back | policy, regulation, confiscation, inflation |

Avoid: abstract vehicles (graphs, functions), niche hobbies, anything that itself needs explaining, brand-specific jokes, violent or crude imagery.

## 3. Mapping table format (write this before prose)

| vehicle part | concept | what it does in the story | number attached |
|---|---|---|---|
| {waiter} | {consensus} | takes orders in sequence | {one at a time} |
| {cook} | {execution} | makes the dish | {50x faster stove} |
| {menu board} | {state/storage} | what's available right now | {updated async} |
| {head server} | {coordinator} | checks all waiters agree | {every N orders} |
| failure: {single waiter} | {sequential bottleneck} | line backs up | {12,000 vs 12 per second} |

Rules: every core concept gets exactly one vehicle part; at least one row is the failure mode; at least one row carries the key number; no vehicle part is left unmapped in the narration.

## 4. Extend, exit, callback, drop

- **Extend** the master analogy across 2–4 mechanism chunks by adding one new vehicle part per chunk ("now imagine a second waiter…"). Never introduce all parts at once.
- **Exit** with an explicit line every time you leave it: "Outside of our restaurant analogy, this means…", "In the real system, the waiter is a…", "So back to the actual product…".
- **Callback** once in the risks or recap beat: "so it's a great kitchen with only one exit door."
- **Drop** a simile the moment it needs a second sentence of justification. Use the literal explanation instead. Never stack a second analogy on top to rescue the first.
- **One-liners** (2–4 per script) for secondary terms: "hashing is kind of like a blender", "a mempool is a waiting room", "a bond is a security deposit". They are used once and never extended.

## 5. Worked examples (non-crypto)

### 5.1 How a heat pump works

Core ideas: (1) it moves heat rather than making it, (2) a refrigerant absorbs heat outside even when it's cold and releases it inside, (3) a compressor squeezes the refrigerant to make it hotter than the room, (4) it can run in reverse to cool, (5) efficiency is 3–4 units of heat per unit of electricity.

Master analogy: **a sponge and a bucket brigade**. Vehicle domain: household.

| vehicle part | concept | story role | number |
|---|---|---|---|
| a sponge | refrigerant | soaks up warmth outside, gets wrung out inside | — |
| carrying the sponge indoors | refrigerant loop | moves heat, doesn't create it | — |
| squeezing the sponge hard | compressor | squeezing makes it release heat, and squeezing is the only part that costs effort | 1 unit of effort → 3–4 units of heat |
| even a cold puddle has water | outside air at 0°C still holds heat | why it works in winter | works down to about −15°C to −25°C |
| carrying the sponge the other way | reverse valve | same machine cools in summer | — |
| failure: a frozen sponge | ice on the outdoor coil | defrost cycle, efficiency drops | — |

Entry line: "Think of it like a sponge. A heat pump doesn't make heat, it carries it." Exit line: "Outside of the sponge analogy, the sponge is a fluid called refrigerant, and the squeezing is a compressor." Callback: "so your furnace is a campfire, and a heat pump is a very well-organised bucket brigade."

### 5.2 How DNS works

Core ideas: (1) computers find each other by IP numbers, humans use names, (2) a resolver asks a chain of servers (root → TLD → authoritative) to translate the name, (3) answers are cached with a time-to-live, (4) if the record is wrong or poisoned you go to the wrong place.

Master analogy: **asking a friend for a phone number**. Vehicle domain: social.

| vehicle part | concept | story role | number |
|---|---|---|---|
| your friend's name | domain name | what you remember | — |
| their phone number | IP address | what the phone actually needs | 4 numbers like 142.250.72.14 |
| the mate who "knows a guy" | recursive resolver | does the asking for you | — |
| the city directory | root server | tells you which neighbourhood directory to check | 13 root server clusters |
| the neighbourhood directory | TLD server (.com) | tells you which building keeps the list | — |
| the building's front desk | authoritative server | has the actual number | — |
| writing it in your contacts | cache with TTL | next time you don't ask anyone | TTL often 300 s to 24 h |
| failure: someone wrote a fake number in your contacts | cache poisoning | you call the wrong person and hand over your card details | — |

Entry: "Imagine you want to call a friend but you only know their name." Exit: "In the real system, the mate who knows a guy is a resolver, usually run by your internet provider." Callback: "which is why the whole internet is basically one very fast game of asking around."

## 6. Quick self-test for a candidate analogy

- Can a 12-year-old picture it in one sentence? (yes/no)
- Does each of the 3–5 components have exactly one vehicle part? (yes/no)
- Can I show the failure mode with the same characters? (yes/no)
- Can I say the key number inside the vehicle? (yes/no)
- Will the callback in the verdict sound natural, not cute? (yes/no)
- Does the vehicle present the subject as ONE admired, well-run whole, with every
  role looking capable? (MUST be yes when the subject is a client
  brand: no gig fleets, drivers, freelancers, bounty hunters, leaking or sinking
  things, and no role mapped onto a cheat or a victim. Build it up.)

Five "yes" including the last → use it. Otherwise pick a different vehicle domain from the table in section 2.

## 7. The alternation technique (how the master analogy is actually spoken)

Do not tell the analogy and then tell the mechanism. **Alternate** them, one to three sentences at a time, and flag every switch so the viewer always knows which world they are in.

```
LITERAL     "Say the new version uses asynchronous state commitments, which basically means the storage doesn't wait for everyone to agree."
ENTER       "Here's an analogy that helps. Imagine a restaurant."
ANALOGY     "Instead of the cooks stopping to update the menu after every dish, a team in the back keeps it updated while they cook."
NEW CHUNK   "Next up is consensus. In our analogy, this would be like one waiter taking orders one at a time…"
FLAG BACK   "In reality, the upgrade separates taking the order from cooking it, so new orders can come in while old ones are cooking."
FLAG IN     "All of this is like having several waiters, with a head server checking their pads every few minutes."
TAKEAWAY    "Simply put, everyone agrees on what's happening faster."
NEXT CHUNK  "Lastly, execution. The kitchen gets a stove that's 50 times faster."   ← analogy first this time
LITERAL     "That's the client rebuilt from scratch, still compatible with the same contracts, 50 times faster."
EXIT        "Outside of our kitchen analogy, this means several transactions run at once as long as they don't touch each other."
```

Rules:
1. Never more than ~3 sentences in one register before switching.
2. Every switch is flagged: "in our analogy…", "in reality…", "on the blockchain…", "outside of our X analogy, this means…", "this is basically what X is doing", "can you see how this story applies?".
3. The key number is said in **both** worlds (50× stove ↔ 50× client; 100 shares at 48 cents on the stall sign ↔ a limit order).
4. One new vehicle part per chunk (cooks → waiters → head server → stove), never the whole cast at once.
5. Chunk ends with a takeaway line in plain words, then the next signpost.
6. Two alternative rhythms are allowed: **story first, term last** (tell the whole story, then "can you see how this applies?", then name the term) for psychological or motivational ideas; **literal first, analogy as relief** ("as an example, to make that easier…") when the literal version is short.
7. Exit explicitly once, call back once in the verdict, and never re-enter after the exit.

## 8. Sub-analogy rule set (mini-simile vs literal)

Give a sub-concept a **one-sentence simile** (used once, dropped in the next sentence) when it is:
- a one-way or invisible process — hashing is "kind of like a blender"; the mempool is "a waiting room";
- an incentive or trust device — a bond is "a security deposit"; a node operator "locks up money and says: ask me anything";
- a social or propagation process — gossip protocol is "gossip in middle school"; an event record is "a phone call and who you called before";
- a probability that would otherwise be a bare exponent — "you'd win the lottery 50 trillion times first".

Explain **literally, no analogy**, when it is:
- a number, ratio, fee or price (185,000 / 3,000 = 62; 98 cents vs 4 cents; $209 vs $308) — numbers go *inside* an analogy, they are never replaced by one;
- an ordered procedure ("step one… step two…"), re-run when a branch changes;
- a list of features, actors or services (three actors, four features, three conditions);
- history, dates, people, tokenomics.

Length test: if the simile needs a second sentence to justify it, delete it and say the literal thing. Count: 2–4 mini-similes per script, never stacked, never extended, never used to rescue the master analogy.
