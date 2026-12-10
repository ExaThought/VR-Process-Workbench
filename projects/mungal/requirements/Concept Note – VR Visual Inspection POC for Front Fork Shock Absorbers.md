# Concept Note – VR Visual Inspection POC for Front Fork Shock Absorbers
Nov 23, 2026 · @Shivam
## Background and objective
At Munjal Showa, every assembled front fork shock absorber is visually checked at the final inspection station before delivery. Inspectors take parts from the cart one by one, check them against the PDI final inspection board, and place each part in the defect bin or the OK bin for delivery. Training new inspectors on this today depends on real parts, real defects and time on the line.

This Proof of Concept (POC) shows how Virtual Reality can recreate that inspection in an immersive, hands-on way. Its main objective is to demonstrate realistic 3D part interaction in VR and show that the real inspection process can be practised safely, repeatably and without stopping production.
## The concept
The user stands in a clean, closed inspection room that mirrors the real final inspection station. A blue cart full of assembled shock absorbers stands to one side, and a red Defect bin and a green OK – For Delivery bin to the other. A floating voice-over screen guides the user, with an SOP screen above it listing the checks. The experience takes about 3–4 minutes:

1. The user is welcomed to Munjal Showa as a quality inspector and briefed on the two SOP checks.

2. They pick up a shock absorber from the cart, turn it, and inspect it up close in normal room light.

3. They place it in the Defect bin or the OK bin, then repeat for the next two parts.

4. They press a floating Check Result button, and each bin shows a green tick if it was sorted correctly or a red cross if not.
## Scope of the POC
The POC is deliberately small so it is quick to build while still feeling real.

| Item | In scope |
| --- | --- |
| SOP checks | 2 of the PDI final inspection board points: dust seal fully fitted and not cut (point 3); fork pipe free of plating fault, peel-off, dent or scratch (point 6) |
| Parts | 3 front fork shock absorbers: 1 good, 1 with a cut dust seal, 1 with a scratched fork pipe |
| Environment | 1 closed inspection room with a cart, two labelled bins, a VO screen and an SOP screen |
| Duration | About 3–4 minutes, 6 scenes, 6 short voice-over lines |
| Hardware | Standalone VR headset (e.g. Meta Quest 3) with controllers |
| Out of scope | Other SOP checks, gauge checks, user login, score storage, multi-language |
## Capabilities and benefits
The POC demonstrates these technical capabilities:

- Natural grab, lift and turn of a detailed 3D shock absorber, with one or both hands

- Fine, realistic defects that are visible only when the part is inspected closely

- Decisions made by physical action, placing each part in a bin, with touch feedback through controller vibration

- Spatial UI: a voice-over screen, an SOP screen and a Check Result button floating in the room

For Munjal Showa, this approach can:

- Train new inspectors without using real defective parts or line time

- Standardise training to the SOP, so every trainee sees the same defects

- Let trainees practise as often as needed in a safe space

- Scale later to all 12 SOP checks, other parts and assessment with scores
## Inputs needed and next steps
To start development, we need from Munjal Showa:

- ☐ CAD files or reference photos of the front fork shock absorber

- ☐ Photos of a real cut dust seal and a real fork pipe scratch

- ☐ Photos of the cart, bins and inspection station

- ☐ Confirmation of headset, branding and voice-over language

Once these are received, the next steps are: sign off the storyboard, build the 3D models and room, develop the interactions, and run an internal review before the POC demo.
