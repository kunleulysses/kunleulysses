# Ulysses Adejokun

I build software in Swift, TypeScript, and Node.js. If you have a minute, start with [the upload that took four tries](#upload-recovery-in-typescript). The screenshots show what the visitor sees after a failed save. The browser test compares all four requests to check that each retry sent the same drawing.

| Work sample | What to look for |
| --- | --- |
| [Release decisions in Swift](#release-decisions-in-swift) | Three positive reports approve one version and leave its successor in testing. |
| [Upload recovery in TypeScript](#upload-recovery-in-typescript) | A browser retries the same drawing through three different failures. |
| [Game content validation in Node.js](#game-content-validation-in-nodejs) | A rejected scene comes back with an authored replacement the client can use. |
| [Journal recovery across services](#journal-recovery-across-services) | Sign in again after a restart and ask a question about the same saved entries. |
| [Book order cancellation in Python](https://github.com/kunleulysses/kunleulysses/tree/main/work-samples/book-foundry) | Try every possible next state for a canceled book order. Only content deletion is allowed. |

### Release decisions in Swift

A creature simulation can expand a new game module to more pets based on feedback. Two releases can share a module ID, so counting feedback by ID alone let the second release inherit the first one's approval. The evaluator now matches both ID and version. The regression test uses the **same three reports** twice. Version one expands. Version two stays in testing. Older, unversioned records still decode, and a rollback report for the current release takes precedence over positive feedback. [Swift package](https://github.com/kunleulysses/aifi-spiral-memory-os) · [Decision function](https://github.com/kunleulysses/aifi-spiral-memory-os/blob/ec37bc470a95c95194bfd00f8773b7385fbf2ca6/Sources/AIFiCreatureCore/GeneratedModules.swift#L165-L183) · [Three regression tests](https://github.com/kunleulysses/aifi-spiral-memory-os/blob/ec37bc470a95c95194bfd00f8773b7385fbf2ca6/Tests/AIFiCreatureCoreTests/CanaryEvidenceTests.swift#L15-L54) · [Merged change](https://github.com/kunleulysses/aifi-spiral-memory-os/pull/1)

Try the [editable rollout replay](https://github.com/kunleulysses/aifi-spiral-memory-os#replay-a-release-decision) on macOS 14 or later with Swift 6. Change the version on the last observation and watch the decision change.

```sh
swift run aifi-creature-demo --replay docs/examples/canary-rollout.json
```

### Upload recovery in TypeScript

In Netlify's Astro starter, a visitor can generate a shape and save it. The change preserves that exact shape for retry and refreshes the gallery only after the server confirms its name. In the browser test, the server returns a 503, the next request disconnects, and the third returns HTTP 200 with a receipt for **another shape**. The fourth attempt succeeds. The test compares all four request bodies and counts gallery reads. It runs the compiled UI against controlled HTTP responses. [Astro example](https://github.com/kunleulysses/astro-platform-starter) · [Upload handler](https://github.com/kunleulysses/astro-platform-starter/blob/63a700f7f6534a0a60d7e0ba99fdc8382d6d8374/src/pages/blobs/_components/NewShape.tsx#L24-L51) · [Browser tests](https://github.com/kunleulysses/astro-platform-starter/blob/63a700f7f6534a0a60d7e0ba99fdc8382d6d8374/tests/upload.spec.ts#L3-L65) · [Merged change](https://github.com/kunleulysses/astro-platform-starter/pull/1)

| First attempt · server unavailable | Fourth attempt · matching receipt |
| --- | --- |
| <img src="https://raw.githubusercontent.com/kunleulysses/kunleulysses/main/media/upload-failed.png" width="280" alt="The generated shape is still visible after a failed save, with a Retry upload button."> | <img src="https://raw.githubusercontent.com/kunleulysses/kunleulysses/main/media/upload-confirmed.png" width="280" alt="The same shape is visible with the confirmation Shape saved."> |

Both screenshots come from one local browser run with controlled server responses. All four attempts sent the same drawing.

Run `npm ci`, `npx playwright install chromium`, then `npm run test:upload` from the repository root.

### Game content validation in Node.js

Sanctuary serves quests, scenes, and characters to a narrative game. If a submitted scene fails its schema, the API returns HTTP 400 with the reason and an authored replacement. The integration test submits an empty scene over local HTTP and passes the returned replacement back through the scene validator. Open the forest fixture to see what the game actually gets, down to the gate's coordinates and the orb's `carry` and `listen` actions. These checks run locally without a model key. [Node service](https://github.com/kunleulysses/featherweight-sanctuary-backend) · [Validation route](https://github.com/kunleulysses/featherweight-sanctuary-backend/blob/69e0b0d58d8753ca1222cd36215757a91b6f63f6/src/api/v1.mjs#L9-L29) · [HTTP tests](https://github.com/kunleulysses/featherweight-sanctuary-backend/blob/69e0b0d58d8753ca1222cd36215757a91b6f63f6/test/api.test.mjs#L21-L57) · [Forest fixture](https://github.com/kunleulysses/featherweight-sanctuary-backend/blob/69e0b0d58d8753ca1222cd36215757a91b6f63f6/fixtures/forest_of_hesitation.scene.json#L2-L8) · [Merged change](https://github.com/kunleulysses/featherweight-sanctuary-backend/pull/1)

With Node.js 20 or later, run `npm ci`, `npm run validate:fixtures`, and `npm test` from the repository root.

### Journal recovery across services

A user uploads three journal entries and asks which moods occurred. The browser test reads the answer over a WebSocket, restarts the local services, signs in again, and reopens the saved dataset. The counts come from the uploaded entries. You can run the example with Node.js 22.13 or later without a model key. [Run the journal](https://github.com/kunleulysses/AI-FI/blob/92a9d7b4ce334c070d6d94b845016187238eef13/journal-workspace/README.md) · [Follow the browser journey](https://github.com/kunleulysses/AI-FI/blob/92a9d7b4ce334c070d6d94b845016187238eef13/journal-workspace/test/journey.test.mjs)

One intermittent registration failure used to leave no diagnostic after the test runner cleaned up. The runner now keeps the failed stage, exit code and a fixed error category. Two focused tests force a failure and check that free-form log text stays out of the report. From the AI-FI repository root, run `node --test journal-workspace/test/runner-diagnostics.test.mjs`. [Regression tests](https://github.com/kunleulysses/AI-FI/blob/92a9d7b4ce334c070d6d94b845016187238eef13/journal-workspace/test/runner-diagnostics.test.mjs) · [Merged change](https://github.com/kunleulysses/AI-FI/pull/18)
