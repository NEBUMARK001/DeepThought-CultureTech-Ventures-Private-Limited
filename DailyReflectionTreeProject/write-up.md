# Daily Reflection Tree: Design & Rationale

## 1. Psychological Grounding
The reflection tree is designed around three distinct axes, grounding everyday employee experiences in established organizational and behavioral psychology:

### Axis 1: Locus of Control (Victim vs. Victor)
Drawing from Julian Rotter’s (1954) concept of Locus of Control and Carol Dweck’s (2006) Growth Mindset, this axis measures whether an employee views their day through an internal or external lens. The questions bypass explicit blame by focusing on *instincts*—e.g., "When you hit a roadblock, what was your first instinct?" This prevents defensive answering and genuinely captures whether the employee defaults to agency or feels acted upon by external forces.

### Axis 2: Orientation (Entitlement vs. Contribution)
Rooted in Psychological Entitlement (Campbell et al., 2004) and Organizational Citizenship Behavior (Organ, 1988). Entitlement is often invisible to the holder, manifesting as frustration over unmet expectations. The questions here force a choice between seeking recognition and seeking team success. By asking "Where did your mind go first?" when expectations weren't met, the tree identifies if the employee's default state is extractive (what do I get?) or additive (what can I give?).

### Axis 3: Radius (Self-Centric vs. Altrocentric)
Based on Maslow's (1969) concept of Self-Transcendence and Batson’s (2011) Perspective-Taking. Stress naturally shrinks our radius of concern. The tree asks who the employee thought of during their most stressful moment. Crucially, the follow-up questions distinguish between "healthy" altruism (where shared purpose makes stress manageable) and "martyrdom" (where thinking of others adds to a self-centric burden).

## 2. Guardrails Against Hallucination & Engineering Determinism
The defining constraint of this project was absolute determinism at runtime.

**Shift-Left AI Usage:** LLMs were used aggressively during the *design* phase—acting as psychological research assistants, adversarial testers for the multiple-choice options, and copy-editors to ensure non-moralizing tone. However, all generated logic was permanently frozen into a structured YAML format.

**Runtime Determinism:** By stripping the LLM out of the runtime, we guarantee zero hallucination. The `agent.py` script acts purely as a routing engine. It evaluates `eval()` conditions based on simple tag-counting signals (e.g., `axis1:internal += 1`). The interpolated variables (e.g., `{A1_OPEN.answer}`) are deterministic string replacements, not generated summaries. This ensures that the system is fully auditable—if an employee follows path A-B-C, they will receive exactly the same reflection every single time.

## 3. Design Choices & Trade-offs
- **Binary Signals:** The tree uses a simple tally system (`internal` vs `external`). While real psychology is a continuous spectrum, forcing a discrete threshold simplifies the decision logic and prevents neutral, "fence-sitting" paths that lead to watered-down reflections.
- **Forced Options:** Free-text inputs were eliminated. While this removes nuance, it forces the user to pick the *closest* truth. This constraint makes the tool a mirror rather than a chat buddy, pushing the user to confront their actual instincts rather than intellectualizing their responses.
- **Non-Moralizing Reflections:** The reflections for "victim/entitled" paths deliberately avoid shame. Instead of "You are being selfish," the reflection reads: "When stress hits, your world shrinks to the size of your own worries. That's a protective instinct." This maintains psychological safety.

## 4. Future Improvements
Given more time, the system could be enhanced by:
1. **Longitudinal State Tracking:** Instead of just summarizing a single day, the agent could write to a persistent database, allowing a Friday summary to interpolate: *"You started the week with a strong external locus, but shifted to internal by Thursday."*
2. **Contextual Branching:** Adding a pre-flight question about the employee's role (e.g., IC vs. Manager) to load slightly different vocabularies for the questions.
3. **Frictionless UI:** Transitioning from a CLI to an interactive web or mobile interface (using React/Next.js) where the choices feel like swiping cards, reducing the cognitive load at 7 PM.
