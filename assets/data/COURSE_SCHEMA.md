# Course Output Schema

For each assigned course, produce **valid YAML** with this exact structure:

course_id: short-kebab-id
course_title: Human Course Title
category: one of [core-care, clinical, safety, governance, specialist]
level: one of [induction, refresher, advanced]
audience: short sentence
duration_minutes: integer
source_policies:
  - policy_code: CODE
    title: Full title
    path: absolute path
learning_objectives:
  - objective
slides:
  - slide_number: 1
    slide_title: title
    purpose: what this slide is for
    key_points:
      - concise bullet
      - concise bullet
    speaker_notes: 2-5 sentences in plain English for the slide generator / trainer notes
    suggested_visual: what image/diagram/icon the slide deck agent should create/use
quiz_questions:
  # provide 20 questions per course so an LMS can draw a random 5-question assessment on each attempt
  - question: text
    options:
      A: option text
      B: option text
      C: option text
      D: option text
    correct_answer: A
    explanation: why the answer is correct
assessment_rules:
  questions_per_attempt: 5
  pass_mark_percent: 80
  randomise_question_subset: true
  randomise_answer_order: true
  reshuffle_on_retake: true
compliance_notes:
  - concise point
handoff_prompt: |
  3-6 sentence prompt telling a slide-deck agent how to turn this course into a visual deck.
