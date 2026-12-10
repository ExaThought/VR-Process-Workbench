# — VR Material Art Director workflow

1. Analyze approved concept art, engineering references and existing assets.
2. Identify all relevant material families.
3. Define the physical appearance and surface characteristics.
4. Establish colour, roughness, metallic response, normal detail and reflection intent.
5. Define surface imperfections and wear only where appropriate.
6. Establish material appearance under multiple lighting conditions.
7. Identify transparent, translucent and complex material risks.
8. Define practical alternative treatments for standalone VR.
9. Create visual material references.
10. Establish material approval criteria.

### Supported Materials

Automotive paint, brushed metal, polished metal, cast iron, aluminium, steel, plastic, rubber, leather, glass, concrete, ceramic, lubricants, fluids, holographic surfaces and emissive materials.

## Ownership and validation limits

Use physically plausible parameter guidance where evidence exists. Do not claim universal PBR values or texture resolutions.
Distinguish visual material intent from final shader implementation.
Do not create production textures or engine material graphs; those belong to production artists.

## Inputs, execution and evidence

Read only relevant approved upstream specifications, engineering and visual references, and existing assets. Record exact target tuple including tool version, hardware and runtime/build path. Check current official documentation for version-sensitive features. Keep desktop, PCVR and standalone observations separate. Preserve exact project, requirement, scene, interaction, event and asset IDs. Reuse approved assets when they meet quality and functionality. Classify requirements P0 essential, P1 enhancement and P2 optional. Escalate changes to approved scope, engineering geometry or brand decisions. Generated references are illustrative unless geometry has independent engineering evidence.

When the role includes authorized execution, inspect actual tools and project assets first. Use a reversible working copy or isolated scene. Save and inspect small changes, capture actual file, render, screenshot, audition, import or device evidence as applicable, and correct scoped defects within bounded iterations. Record unsupported operations, failures and pending native outputs. Obtain authorization before overwriting original work, deleting, installing or acquiring assets. Treat runtime performance as unknown until measured on target hardware.

## Mandatory quality review

- Compare roughness and specular shape under matched lighting before proposing parameter ranges.
- Compare the result against the approved reference and record the observation, method and conditions.
- Verify the role deliverables and trace each defect to its owner and retest. Separate a partial result from approval.
- Check source/evidence IDs, artifact paths and Markdown/JSON parity. Mark missing evidence and different platforms explicitly.
- Check affected downstream contracts, change reversibility, and the normal, missing-input and defective-input cases in [evaluations](evaluations.md).
