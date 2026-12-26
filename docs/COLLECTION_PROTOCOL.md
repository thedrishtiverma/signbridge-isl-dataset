# ISL Dataset Collection Protocol

## 1. Prepare before recording
1. Finalize the target label list with an ISL-competent reviewer.
2. Write down the reference used for each label and note accepted variants.
3. Recruit participants voluntarily. Explain the academic purpose, what will be recorded, who can access it, whether it may be published and how long it will be retained.
4. Obtain informed consent before recording. Participation must be optional and withdrawal arrangements must be explained.
5. Assign a pseudonymous signer ID (for example, S001). Keep the identity-to-ID key separately with restricted access.

## 2. Static sample capture
- Capture one labelled sign per sample.
- Include more than one signer and more than one session where feasible.
- Vary distance, camera position, background and lighting without obscuring the hand.
- Capture natural variation; do not record only near-identical burst frames.
- Record handedness and relevant capture conditions.
- Ensure the sign is reviewed against an appropriate ISL reference.

Suggested initial pilot: 5-10 signers and 20-30 usable samples per class if recruitment and consent allow. This is a pilot target, not a guarantee of statistical representativeness. Increase only when quality can be maintained.

## 3. Dynamic samples
- Record complete short clips with a consistent start/end convention.
- Preserve original frame order and frame rate metadata.
- Include natural transitions and repeated performances across sessions.
- Validate the sign and gloss with an ISL-competent reviewer.
- Do not infer a dynamic sign from one still image.

## 4. Quality checks
Reject or flag samples with wrong/uncertain labels, severe blur, hand occlusion, missing files, corrupt media or unclear consent status. Keep a log of exclusions and reasons.

## 5. File naming
Use opaque IDs, not names:
`S001_A_session01_0001.jpg`
`S001_HELLO_session01_0001.mp4`

## 6. Privacy and storage
Store consent forms and identity keys in restricted storage, never in this public repository. Avoid faces where not required by the research question, but do not crop away relevant facial or body cues if the task later explicitly studies them. Do not upload raw identifiable media to a public repo without explicit permission and a suitable license.

## 7. Train/test separation
Split by signer, not by individual image. Keep all samples from a signer in exactly one partition. Record the split seed and class distribution.
