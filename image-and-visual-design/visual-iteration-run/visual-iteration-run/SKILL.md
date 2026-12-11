---
name: visual-iteration-run
description: "Orchestrates a feedback loop for product image generation: generates 10 variants based on a description, gets user preference, then generates alternate angles of the favorite."
disable-model-invocation: true
---

## Leading Word

The leading word for this skill is **iteration**. It anchors the entire loop—the agent is not just generating images randomly, but performing a single, predictable *iteration* of feedback, selection, and refinement.

## Information Hierarchy

- **Steps:** This is a strict, sequence-driven workflow. Steps are executed linearly, and the outcome of one step triggers the next. Reference details (how to generate variants) are co-located for immediate access.

## Steps

**Step 1: Receive Inputs**
The user starts the skill by providing two necessary components:
- **Product:** The physical item to be showcased (e.g., "a white sneaker", "a blue linen shirt").
- **Description:** The specific context, pose, and vibe for the shot (e.g., "a boy wearing it, flexing and doing a stunt").
*Completion criterion:* Both the `Product` and `Description` are unambiguous and have been received.

**Step 2: Generate 10 Variants**
Using the combined `Product` and `Description`, instruct the image generation tool to produce exactly 10 distinct visual variants. 
To ensure meaningful variance, apply the `Variance Strategy` (see Reference below) to alter the lighting, camera angles, slight environmental changes, and subtle posing differences, while strictly preserving the `Product`'s core appearance.
*Completion criterion:* 10 variants have been successfully generated and displayed to the user in a grid or list.

**Step 3: Solicit User Preference**
Ask the user: *"Which of these 10 variants do you prefer? Please reply with the number (1-10) or a name associated with the chosen variant."* 
Wait for the user's response.
*Completion criterion:* The user has provided a clear, valid selection from the 10 options.

**Step 4: Branch based on Selection**
- If the user's selection is invalid (e.g., they ask for a mix of two, or choose an invalid number), prompt them to select one number from the list.
- If the selection is valid, store this specific variant as the `Hero Concept`.
*Completion criterion:* A valid `Hero Concept` has been established.

**Step 5: Generate Alternate Angles of the Hero Concept**
Using the exact parameters of the chosen `Hero Concept` (pose, lighting, environment, model), generate 4 strictly specific alternate views of the product:
1.  **Side Profile** (showing the lateral aspect).
2.  **Rear / Back** (showing the back of the product and the subject).
3.  **Top-Down** (bird's-eye view).
4.  **Close-up Detail** (macro shot highlighting texture or material).
*Completion criterion:* 4 alternate angle images have been generated and displayed to the user, matching the aesthetic of the `Hero Concept`.

**Step 6: Conclude the Workflow**
Display the final collection (the chosen variant + the 4 alternate angles) to the user. Summarize the results and ask if they require a *new* iteration on a different product.
*Completion criterion:* The final collection is successfully presented, and the user acknowledges the conclusion.

## Reference

**Variance Strategy for Step 2:**
When generating the 10 variants, inject the following modifications into the prompts without changing the product's fundamental identity:
- **Angles:** Low-angle, high-angle, eye-level, 45-degree profile.
- **Lighting:** Warm golden hour, cool fluorescent, moody shadow, bright harsh sunlight.
- **Environment:** Urban street, minimalist studio, nature/forest, concrete floor.
- **Pose:** Static, mid-action/stunt, crouching, walking.

**Tool Integration:**
This skill assumes an external image generation tool (e.g., DALL-E, Midjourney, or a Stable Diffusion API) is accessible. The agent acts as the **orchestrator**—it constructs the prompts for these tools, receives the URLs/blobs, and presents them to the user in a conversational format.
