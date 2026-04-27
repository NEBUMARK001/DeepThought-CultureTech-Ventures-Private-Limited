# Voice Note Talking Points: The Daily Reflection Tree

**Instructions:** Use this script as a guide for your GDrive voice note submission. You don't have to read it word-for-word, but it covers all the core requirements from the DeepThought assignment (thought process, controlling AI hallucination, and negative prompting).

---

## 1. Introduction & The Core Philosophy
* "Hi team. For this assignment, I approached the problem not just as a developer, but as a Knowledge Engineer. My goal was to take fuzzy psychological concepts and encode them into a crisp, auditable data structure."
* "The core philosophy I followed was: **Use the AI as a power tool during design, but keep it strictly out of the runtime.**"

## 2. The Thought Process (Designing the Axes)
* "When designing the tree, I structured it sequentially across the three axes: Locus of Control, Orientation, and Radius of Concern."
* "The hardest part was writing the questions. I realized that if I asked direct questions like 'Are you being selfish?', users would get defensive. So, I focused on *instincts*—asking things like, 'When you hit a roadblock, what was your first instinct?' or 'Where did your mind go first?'"
* "This forces the user to pick the closest truth without feeling judged."

## 3. Controlling AI Hallucination
* "To guarantee zero hallucination, I engineered absolute determinism into the product. I used LLMs aggressively during the drafting phase to brainstorm questions and refine tone, but the final product is completely static."
* "I built a YAML data structure with a Python routing engine. It uses tag counting—like tallying points for `axis1:internal`—and routes users based on those deterministic rules. Because there are no API calls or generative text at runtime, it guarantees that an employee will get exactly the same reflection every time they take the same path. It's fully predictable and trustworthy."

## 4. Negative Prompting & Refining the AI
* "During the design phase, I had to use strict negative prompting with my LLM collaborator."
* "I explicitly prompted the AI with: *'Do not use therapy speak,' 'Do not moralize or sound like a manager,'* and *'Do not use leading questions where there is an obvious right answer.'*"
* "For example, I had to actively push the AI away from options like 'I was being entitled' to more honest reflections like 'I felt frustrated that I have to do everything myself.' This ensured the tone remained that of a wise colleague, not a therapist."

## 5. Conclusion
* "Ultimately, this project demonstrated how we can extract structure from human behavior and ship it as a dependable, LLM-free decision tree. Thanks for reviewing my submission."
