# Assessment Spec

Use this ruleset when turning the course YAML into an e-learning assessment.

## Target behaviour

- Each course has a bank of **20 multiple-choice questions**.
- Each learner attempt should draw **5 questions at random** from that bank.
- Each question must show **4 possible answers**.
- Only **1 answer** is correct.
- The LMS or player should **shuffle answer order** on each attempt if supported.
- The learner must score **80%** to pass.
- With 5 questions per attempt, that means **4 out of 5 correct**.
- If the learner fails, the retake should draw a **new random set of 5 questions** from the same 20-question bank.
- Some overlap is acceptable, but the platform should reshuffle where possible.

## Minimum implementation fields

For each course, use:

- `quiz_questions` as the 20-question bank
- `correct_answer` as the key for the right option
- `explanation` as learner feedback or review text

## Platform notes

If the target platform supports quiz engines natively, configure the random draw and pass mark in the LMS.

If the target platform is slide-only, still keep the 20-question bank intact and pass this spec to the developer building the assessment layer.

## Engagement requirement

Do not rely on the final scored quiz alone.

The course should also include lightweight in-module interactions where supported, for example:

- click to reveal more information
- match the item to the correct description
- drag and drop into the correct category or sequence
- hotspot or tap-to-explore diagrams
- short knowledge checks between content sections

These interactions should support attention, recall and understanding, not just decoration.
