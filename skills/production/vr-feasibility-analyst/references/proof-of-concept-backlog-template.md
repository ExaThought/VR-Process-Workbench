# Proof-of-concept backlog template

Rank tests by the decisions they unblock. Avoid turning proofs of concept into full application builds. State which scoped requirement will remain unverified if the test cannot run.

| ID and order | Question and linked requirements/risks | Target and fixture | Procedure and observations | Acceptance and decision rule | Owner, dependency and status |
| --- | --- | --- | --- | --- | --- |
| POC-001 | [Hypothesis, FEA and RSK IDs] | [Physical device, build, representative assets and workload] | [Baseline, variables, tools, conditions, artifacts] | [Known criteria, pending thresholds, and consequences of each outcome] | [Role, DEP IDs, proposed/running/blocked/completed] |

Use a baseline and change only the variables needed for the decision. Record quality criteria and objective measurements, expected workload and failure cases, physical test conditions and run length when relevant. For standalone VR, exercise real interaction, scene content, and operating conditions. Measure thermal and sustained behavior where it affects the decision. A documentation lookup or missing CAD file is a dependency. A POC answers a practical uncertainty after prerequisites are available.

Keep known functional checks distinct from pending quantitative thresholds. Use defined, partial, or pending acceptance status. List only prerequisites for running the test as POC dependencies. If a baseline can be measured before acceptance thresholds are approved, record the missing thresholds in pending criteria and link their approval to the acceptance gate. Report what would support, reject, or leave the hypothesis unresolved. Record results and evidence only after an actual test. A test plan establishes no project performance.
