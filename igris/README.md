# IGRIS — Neural Production Studio

IGRIS runs a local VR/XR production desk for Windows. Open [Start-IGRIS.cmd](../Start-IGRIS.cmd) from Explorer, or run the following from the repository root with Python 3.11 or later.

```powershell
py -3 -m igris --open
```

The default address is [127.0.0.1:8765](http://127.0.0.1:8765). Keep the server window open while using the studio. Ctrl+C stops it. The shipped React dashboard, neural map, icons and Three.js viewer load from that server. Normal use requires only Python, a browser and this repository. A second launch opens the studio already using the same data directory.

## First project

1. Choose **New project**. Enter the objective, attach the brief or SOP, set hardware and constraints, then select a workflow. The wizard shows the specialist dependency closure before creation. **No tasks yet** creates a project for research and file registration. Add assignments later in **Execution Center**.
2. Open **Approvals** and inspect the stage scope. An owner records their identity, decision and evidence. A conditional approval remains a hold until the owner records that its conditions are satisfied. Use **Request approval** for a decision that affects a specific assignment and its dependants.
3. Select a ready task in **Execution Center**. Choose **Start** for manual work. Register output files from that task's inspector and submit them for independent review. The next specialist receives accepted upstream artifacts when their assignment starts.
4. Review the submission in **Quality Control**. Record the reviewer identity and evidence. Optionally identify the reviewing specialist and a measured score. Rejection records a defect. Retry the task, upload the revision and retest it. Previous files and verdicts remain available. The project's retry limit bounds correction attempts.
5. Use **Activity History** and **Neural Brain** to replay the journal. Select **Graph** to inspect task, artifact, approval and review relationships. Open **Projects → Export package** for the project's JSON manifest, recorded decisions, history and original artifact files.

The registry contains 79 specialists in 13 stages. A first launch indexes the existing Motul discovery package when it is present in the repository. Its source IDs and pending decision are retained. Settings also offers a distinctly labeled synthetic demonstration project.

## Storage and recovery

The default data directory is `.igris` at the repository root. `studio.sqlite3` holds the workflow, registry configuration, versioned records and event history. `files` holds originals and skill package snapshots by SHA-256. The UI displays original file names. **Open location** selects the stored copy in Windows Explorer. To back up the entire studio, stop the server and copy the whole data directory. A project export is a portable evidence package. Use a full data-directory backup for restoring a runnable workspace.

```powershell
py -3 -m igris --home D:\StudioData\IGRIS --port 8766 --open
```

Add `--no-seed` to start a fresh data directory without the reference project. Studio transactions persist before live events are sent. Manual tasks retain their status across restarts. An interrupted provider job becomes a failed task that needs review or a retry. An interrupted native tool operation leaves an uncertain receipt. Inspect the editor before authorizing another operation.

The studio shares the repository's skill registry and dependency resolver with the [command-line orchestrator](../orchestration/README.md). Browser work orders have their own database. The Motul import is a snapshot, and the studio does not synchronize decisions back to earlier CLI journals.

## Files and skills

**Asset Library** accepts local uploads of up to 32 MiB per file. It supports original downloads, Markdown and text previews, PDF display, local DOCX text extraction, image comparison, audio/video playback and self-contained GLB/glTF rotation and zoom. PDF text extraction uses a locally available `pdftotext`. Availability of a text preview is separate from availability of the original. Native editor and large build files can also be tracked as path references in versioned asset records. A registered path alone does not grant access to its contents.

Use **Skill Library → Import skill** for a SKILL.md, a directory/repository, or a ZIP/.skill package. Include YAML front matter with a lowercase hyphenated name and description. An optional sibling `skill-metadata.json` supplies string arrays named `inputs`, `outputs`, `dependencies` and `required_tools`. Dependency values identify registered skills. Imports retain versioned source and supporting files, begin disabled and never execute packaged scripts. Inspect the contents, configure the stage and dependencies, run **Test structure**, then enable the package. Structure validation checks the definition and dependency graph. Evaluate specialist behavior separately using its packaged scenarios.

## Optional connections

The default configuration has no external providers or MCP endpoints. Copy the relevant entries from [connections.example.json](connections.example.json) into `.igris/connections.json`. Enter the model identifier served by your installation. Use **Settings → Reload configuration**, then **Tool Connections → Discover models** where supported. For OpenAI, set the named credential environment variable before starting the server. The browser receives connection metadata only.

The studio and the project must both permit connected operation for external inference. Set the project's network mode in **Projects → Edit active project**. Local Ollama and LM Studio accept numeric loopback addresses in offline mode. Configure those services themselves to use a locally installed model. A dispatch sends the recorded objective, relevant project configuration, skill definition, bounded source excerpts and available skill references. The operator confirms each dispatch. Returned work enters independent review.

For per-skill settings, add a `skills` object to a provider entry and key it by the registered skill name. Available overrides include `model`, `max_output`, `timeout`, `context_chars` and supported `reasoning` settings. An optional numeric `token_budget` screens requests using recorded project token usage and the configured output allowance. It provides a preflight estimate. Actual usage and billing depend on the provider. Missing token measurements display as unavailable. The Codex adapter uses an installed, authenticated CLI in a temporary directory and a read-only sandbox.

MCP connections are named entries under the `mcp` object. Match the resource name assigned to the task, for example `Blender MCP` or `Unreal MCP`. For Streamable HTTP, supply the actual endpoint `url` and an `allowed_tools` array. For stdio, set `transport` to `stdio` and provide a trusted absolute `executable`, an `arguments` array and `allowed_tools`. Stdio requires connected mode. The server starts the configured executable for that request. Use the actual MCP server transport exposed by the integration. A native editor socket may need its MCP bridge running separately.

**Probe tools** negotiates MCP and lists the actual operations. To invoke one, select a matching running assignment and explicitly authorize its name and JSON arguments. Both discovery and the configured allowlist must include the operation. An integration installed in another host requires its own studio connection configuration. Last successful probes and call receipts are historical observations.

The HTTP adapters follow the [MCP transport specification](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports), [Ollama chat API](https://docs.ollama.com/api/chat), [LM Studio compatibility documentation](https://lmstudio.ai/docs/developer/openai-compat) and [OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses/create).

## Development and verification

The backend uses Python's HTTP, SQLite, ZIP and JSON libraries. React JSX and CSS provide the interface. A custom SVG graph supports keyboard selection and an optional depth projection. Three.js loads on demand for model previews. The browser uses server-sent events to refresh a project from its persisted journal. The studio is designed for one trusted local operator. Actor and reviewer names are entered by that operator. They are audit labels, without identity-provider authentication.

```powershell
py -3 -m unittest -v orchestration.test_workflow igris.test_studio
cd igris
npm install
npm run build
npm run test:browser
```

Developer builds require Node.js. Browser checks require a Chromium binary compatible with the pinned Playwright Core package. Set `IGRIS_CHROMIUM` to its executable or install Playwright's matching Chromium. Set `IGRIS_PYTHON` if the Python interpreter is unavailable as `python`. Browser checks create a temporary studio, block off-site requests, exercise review and persistence, and render a local glTF fixture. Provider and tool protocol tests use loopback fixtures. Validate real editor operations and physical headset behavior with the target installations.
