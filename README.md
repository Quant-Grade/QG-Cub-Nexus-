# Cub Nexus

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Agent coordination

Cub Nexus is the public study of Cubs Meet Up, a file-based workspace for cooperating agents. I needed a reader that could recover a previous round while the next writer was still working.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Cub-Nexus-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Cub-Nexus-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-exchange.md)

## Read the last complete handoff

Selecting the newest file is cheap. Proving that it belongs to the intended reader and has a matching confirmation costs another check, but gives the reader a reason to fall back.

![Claim → Write → Confirm → Recover. Round 12 written. No confirmation. Resume round 11.](docs/decision.svg)

**File handoff implementation · in-memory model.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

Cub Nexus presents the handoff design from the Cubs Meet Up workspace. It coordinates file-based handoffs between roles that can finish at the same time, restart separately or receive a message long after it was written. The interesting part is how the reader decides what it can trust.

## An interrupted checkpoint

The writer identifies the intended role and round before claiming a slot. A second writer that encounters an occupied name keeps its competing submission as evidence. A completed checkpoint includes both the payload and a record of the bytes deposited. If the first writer stops after creating the payload, the reader sees an incomplete checkpoint.

The recovery reader examines rounds in descending order. A missing confirmation or a disagreement about the recorded content disqualifies a candidate. The reader reports the rejected rounds alongside the highest valid result. If none qualify, the correct answer is that recovery has no usable checkpoint.

<details>
<summary>Inspect the responsibilities</summary>

- **Submission** · An exclusive slot resolves simultaneous writers. Preserve collision evidence.
- **Integrity** · Check the saved body against its companion record before accepting the payload.
- **Recovery** · Return the selected round alongside every higher round rejected and the reason.

</details>

## Delivery and acceptance

A handoff can pass through a queue, arrive at the receiving side and get acknowledged before the assigned agent ever acts on it. Each observation answers a different question. The archived materials also describe more than one receipt format. Two records with similar filenames cannot be assumed interchangeable.

## The sentence that changes the handoff

“I observed the repair” and “I will repair it” put different obligations on the next shift. A draft checker looks for first-person commitments and separates them from descriptions of somebody else’s work. It also flags slang inside sentences carrying evidence. I want room for personality in team chat and a precise record when someone takes responsibility. A wording check can flag ambiguity. Only the recipient can confirm what they accepted.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![All complete — Resume round 12](art/first.svg)

Compare round 12 with an interrupted write and a collision. The reader walks backward, preserving each rejection until it finds one coherent record.

![Interrupted — Resume round 11](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| All complete | Resume round 12 |
| Interrupted | Resume round 11 |
| Collision | Resume round 10 |
| Different role | Resume round 11 |
| Damaged only | No safe handoff |
| No submissions | No safe handoff |

The model groups already captured submissions. Filesystem locking, transport and durable queues belong to the full implementation.

**Look closer.** Interrupt the newest write, then introduce two competing submissions. Follow the rejected rounds as well as the first usable one.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "records": [
    [
      10,
      "review",
      "A",
      "A"
    ],
    [
      11,
      "review",
      "B",
      "B"
    ],
    [
      12,
      "review",
      "C",
      "C"
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Cub Team continues the design question from delivery to independent acceptance.

**Continue to [Cub Team](https://github.com/Quant-Grade/QG-Cub-Team-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
