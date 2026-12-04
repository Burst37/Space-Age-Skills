# File formats

The table below lists the files that carry a Craft Anything format version and how older and newer
versions are handled. When a file has migration steps, Craft Anything parses it into raw JSON or
TOML, runs the steps up to the current version, then decodes it into Rust types. The step runner
is `crates/engine/src/versioned.rs`.

| File | Owner | Current version | Older files | Newer files |
|---|---|---|---|---|
| `<project>/craft.json` | `engine::workspace` (`Manifest`) | `MANIFEST_VERSION` = 7 (`version`; missing = 0; 3 adds `approvals`, 4 adds the saved builder session's mode `agent_session_deep`, 5 adds the current capture's mode `capture_deep`, 6 adds the toolchain a move to another language was confirmed with, `toolchain`, 7 adds the optional website-language choice `website_language`; a version-3 session and a version-4 capture migrate as Deep) | brought forward, saved as current | opened read-only: saving is refused, also by a build that read the file before a newer one brought it forward (builds before version 6 don't check this, so close them before running a newer one on the same project) |
| `<project>/inbox/build-progress.json` | `engine::workspace::progress` (`BuildProgress`; written only by the rebuild run) | `BUILD_PROGRESS_VERSION` = 2 (`version`; missing = 0; 2 adds `checked`, the round kept while nothing it looked at changes) | brought forward; an absent file starts with no counted turns | the build stops and the record is left unchanged |
| `<project>/inbox/queued-request.json` | `ai::rebuild::queued_request` (`QueuedRequest`; written before a run joins the queue) | 3 (`version`, required; `message` and original request time `asked`, optional `shown`, `shown_pictures` and `carried_notes` defaulting to empty lists; carried notes record their id and original text, shown text, pictures and known time; schema derived from the record type) | version 1 has no carried-note identities, so separately waiting notes are preserved; versions 1 and 2 have no request time and migrate with the Unix epoch; an absent file means no queued request | the start stops and the record is left unchanged |
| `config.toml` (`settings::config_dir()`) | `engine::settings` (`Settings`) | `SETTINGS_VERSION` = 2 (`version`; missing = 0; 2 moved `[engines.ghidra] enabled` to `deep_mode`) | brought forward | loaded, never saved over |
| `<name>.cany/project.toml` | `engine::project` (`ProjectMeta`) | `FORMAT_VERSION` = 1 (`format_version`, required) | brought forward | refused, with "update Craft Anything" |
| `<project>/transcript.json` | `ai::context` (the API builder's conversation) | `TRANSCRIPT_VERSION` = 2 (`{version, deep, history}`; a version-1 transcript counts as Deep) | read as before; one without `deep` is resumed only in Deep | skipped when resuming (see [Newer files](#newer-files)) |
| `<project>/app/mechanics.json` | `engine::mechanics` (written by the builder, read by `MechanicsCheck`) | `MECHANICS_VERSION` = 1 (`version`; missing = 1) | — | the check fails and says so |
| `<project>/checks/round-N/self-test.json` | `engine::self_test` (written by the built game's `--self-test`, read by `SelfTestCheck`) | 1 (`version`; missing = 1) | — | the check fails and says so |
| `<project>/usage.json` | `engine::workspace` (`ProjectUsage`; written by builds and questions) | `USAGE_VERSION` = 2 (`version`; missing = 0; 2 adds `restarted`, so a build that reads up to 1 refuses a restarted record instead of saving it without the mark) | brought forward, saved as current; a version-1 record without `restarted` migrates as `false`, one that has it keeps it; absent `tokens_incomplete` means no missing token counts were recorded | read as far as its fields are known, never written over |
| `<project>/questions.json` | `engine::questions` (`AskedQuestion`, written by `rebuild_question_ask`) | `QUESTIONS_VERSION` = 1 (`{version, items}`) | read as before | read as far as its fields are known |
| `<project>/pinned/<n>/pin.json` | `engine::pins` (`Pin`) | `PIN_VERSION` = 3 (`version`; missing = 1, any other value that is not a whole number is refused; 2 records the selected program for a copied direct launch; 3 marks a website's pin, `site`) | brought forward | read as far as its fields are known, never written over (renaming is refused) |
| `<folder>/standin.json` | `engine::tools::standin_tools` (`analysis::standin::StandIn`; written only by `web_standin_build`) | `STANDIN_VERSION` = 2 (`version`, required; 2 adds each sample's place in the recording, `order`, and `write` for an answer to a write; a version-1 file has neither: its answers replay in turn, and a write gets each one once) | brought forward | refused, with "update Craft Anything", and never written over |
| `<folder>/craft-pseudocode-export.json` | `engine::tools::program_facts_tools` (`ExportState`; written by `native_source_folder_write`) | `EXPORT_STATE_VERSION` = 2 (`version`, required; 2 records the source of each function) | version 1 records migrate as built-in code, preserving completed files | refused and never written over |
| `<project>/feed.json` | `engine::feed` (written by the run and answer clients) | `FEED_VERSION` = 6 (`{version, items}`; a bare list = 0; 4 adds `PlanDismissed`; 5 stops open steps at a run's end; 6 adds optional `Ask.submission` delivery identity) | older answers retain their legacy meaning with no submission identity; saved as current | never written over; the conversation is rebuilt from the project for display |
| `<project>/inbox/<id>.delivery.json` | `engine::inbox::delivery` (written while holding the request's sidecar OS lock) | `format = "craft-anything-inbox-delivery"`, `version = 1`; request id, submission hash, answer hash and `staged`/`delivered` state | absent means no receipt, not proof of delivery | unsupported, malformed, linked, non-regular and oversized records are preserved and the submission is refused |

A saved `User` message with pictures is `{text, pictures: [paths]}`, where the pictures are the
copies in the project's `attachments/`; one without pictures stays the plain string earlier
versions wrote.

Other JSON in a project (`assets.json`, `inbox/` except `build-progress.json`, `queued-request.json` and `*.delivery.json`, `checks/`,
evidence records) has no version yet; add one the first time its shape changes.

The queued request keeps the person's words, attachment paths and original request time, not a
builder choice, mode, run budget or queue position. The next manual start restores it when no
new message was supplied. Version 3 requires the original `asked` time, including its subsecond
precision. Versions 1 and 2 lacked it and conservatively use the Unix epoch, so restarting cannot
make an old request clear a later timestamped Ghidra stop. A new explicit message keeps its own
request time. The file is capped at 16 MiB; malformed, oversized, unreadable and newer records are
never treated as an absent request or overwritten. Reading does not consume it. Starting a
worker removes the matching saved record; a failed start or a pause leaves it for retry. This
backup does not provide exactly-once delivery across a crash after the worker has started.

## Stand-in cached responses

Version 1 stand-in files retain a recorded 304 when no usable cached body was saved. Those samples
remain in the file for diagnostics, but replay skips them within the best matching path, query and
operation group. If that group has no usable answer, it reports `cached_body_unavailable` instead
of sending a bare 304 to a fresh client. A usable cached body is still stored and replayed as a 200
with `was_not_modified: true`. This interpretation also applies to existing v1 files; the persisted
shape and version are unchanged.

## Resumable pseudo-C exports

Version 2 records each function's `source`: its decompiler (`engine`), the returned function's
`entry` in the built-in address space, and `engine_entry` when Ghidra loaded the program elsewhere.
The engine version and selected language are kept when known. The map key and file name use the
requested entry, so a returned containing function cannot change the resume key. `structured` is
null when the decompiler does not report that property.

Version 1 used only the built-in lifter. Its migration records that source for each function and
keeps its `structured` flag. Existing code files are left alone: later runs can finish the same
folder with Ghidra, with each old and new file still attributed to the engine that wrote it.
The state records what was written; completion and source counts check which files still exist.
A missing file counts as unfinished even when a call's writing budget is zero.

The state must be a regular file of at most 256 MiB. Broken, unrecognised and newer states are
refused before files are written. The generated schema is
[`pseudocode-export.schema.json`](schemas/pseudocode-export.schema.json).

## Damaged project conversations

`feed.json` reads accept regular files up to 64 MiB. Missing files use the project's manifest
history. An unreadable, oversized or newer file stays untouched: the writer keeps that failed
read and cannot save fallback history over it, even if the file becomes readable during a run.
Reopening the project starts a new read.

Readable bytes that are not a supported feed use the manifest history with a notice. Before
replacing them, a save creates a new file in the project's `feed-recovery/` folder, writes the
exact original bytes and syncs the copy (and, on Unix, its parent folders). It neither replaces
nor deletes existing recovery files. The saved notice names the complete copy; a failed copy
leaves `feed.json` unchanged and reports the failure. If those damaged bytes changed since the
writer loaded them, saving asks the person to reopen instead. Ordinary later saves do not make
new copies. Damaged-byte preservation itself does not change the item shape; version 6 adds the
separate reply-delivery identity described below.

## Inbox reply delivery

A recorded reply opens its existing `<id>.request.json` and reserves `<id>.request.lock` with
an OS file lock, writes a `staged` receipt, saves the shown words and submission identity in
`feed.json`, then publishes `<id>.answer.json`. A failed save returns before publication. A
failure that leaves no published answer keeps the saved words and pending question; a later
changed reply can replace that pending submission. If the answer write succeeds but the
following inbox sync fails, the answer is already visible: an exact retry retries the sync,
and a changed reply is refused.
The identity is SHA-256 of the JSON tuple `(request id, complete Answer, shown words)`, and a
separate SHA-256 binds the canonical serialized `Answer`. Equal shown words with different
approval choices therefore remain different submissions. Receipt reads are capped at 4 KiB;
request writes and bounded reads are capped at 1 MiB. Answer reads and
serialization are capped at 64 MiB; oversized answers fail before staging or persistence.
Submission hashes stream the canonical JSON without allocating another copy of a reply.
An observer that does not hold the reservation pairs an answer only with a receipt identity
that agrees before and after its read. A changing identity is retried a bounded number of
times, so a changed retry cannot borrow an older staged submission's identity.

The waiter takes the same sidecar lock before either consuming an answer or withdrawing the
question. An accepted save finishes before cancellation: a published answer wins, while a
failed save lets cancellation withdraw the request. Answer/receipt identity mismatches,
invalid receipt content or file shape, unsupported receipt versions and size-limit failures
end the wait immediately. Potentially transient file-access failures (`FileError` or `NoPermission`,
including Windows sharing violations) get a separate two-second consecutive retry budget,
bounded also by cancellation and the ask deadline. A healthy pending read clears that short
budget, not the ask deadline. When an unreadable wait ends, the request is withdrawn before
the error returns; its answer and receipt bytes are preserved for recovery. A failed
withdrawal is reported as such, with no claim that the request ended.

The receipt's `delivered` state is retained proof of publication, not acknowledgement that an
agent received the answer. A readable matching answer already supplies that proof while its
receipt is still `staged`. Before handing the answer to its caller, the waiter confirms and
syncs the receipt, then removes or tombstones the request. Potentially transient finalization
access failures get a separate two-second budget inside that same active wait, bounded also
by cancellation and the ask deadline. Between attempts the waiter releases the reservation
and re-reads the answer and receipt; a successful read does not reset this finalization budget.
The question and approval tools do not need to issue a second wait for a transient failure.
A permanent failure, or an exhausted finalization budget, returns an error without handing
out an answer. Publication evidence is retained, and the error identifies the original inbox
ID. If the request remains live, an inbox caller can retry that same ID after access is
restored; asking the question or approval tool again creates a new request and does not
resume this saved answer. Changed replies remain refused. The request is not retired ahead
of confirmation, because a failed
confirmation would otherwise leave no live request for that recovery. If withdrawal reports
an error after making the request absent or empty (for example, a tombstone sync failure),
the waiter checks that terminal state again while holding its reservation, logs the failure,
and returns the answer once; a later wait cannot recover it from the ended request.
This guarantees the runtime handoff; it does not establish crash-atomic acknowledgement or
durability for a failed sync.
A successful wait removes or tombstones its request before returning the answer, so later waits
cannot hand out that answer again even if answer-file cleanup fails. On Unix, receipt
publication and saved-feed replacement sync their parent directories. A retry of the exact
published submission succeeds without repeating persistence, including after consumption.
A different payload is refused once published.

The request data stays readable while the separate coordination file is locked, including
on Windows. Listing requests never acquires that lock, so persistence can call back into
feed loading without waiting on its own reservation. Older pending requests acquire a
sidecar on first use. Every holder rechecks the immutable request after acquiring the lock.
Terminal cleanup removes or tombstones the request before removing its sidecar; request IDs
are never reused, so neither a previously opened handle nor a recreated sidecar can revive
an ended question. A failed cleanup may leave an unused sidecar, which the owned inbox keeps.

Confirmed receipts are deliberately retained as delivery tombstones after consumption: their
identity and answer hash distinguish an exact retry from a changed reply after both request
and answer files are gone. Expiring them on a timer would break that retry guarantee. Each
receipt is capped at 4 KiB and contains no copy of the reply text. They remain with this
project's history and are removed with its owned inbox when the project is deleted; there is
no age-based background cleanup. Unknown or malformed receipt files are left unchanged.
Staged receipts referenced by saved feed rows are retained too: their current submission
identity lets a stale writer distinguish its older reply from a later saved, unpublished
reply. Removing that evidence on withdrawal would break the merge decision and could leave
the newer words unprotected. Both states follow the owned inbox's project lifetime.

Display readers project a clone of saved or live writer data on a worker. A receipt-bound row
is shown answered only when its identity matches the readable answer or confirmed receipt.
Otherwise its words remain visible with pending-delivery guidance and a still-waiting question
remains answerable. Version 5 and earlier rows have no identity and keep their legacy meaning.
Only an absent request entry or an empty withdrawal tombstone proves that a question ended;
an unreadable request is not treated as withdrawal. Before projecting a terminal request as
withdrawn, the reader rechecks its delivery receipt to preserve concurrent confirmation.
Projection notices are translated by the UI before literal question and reply values are
inserted; CLI and MCP keep their English wording. They are not written back into the conversation. UI reply writes also run on a
worker; a failed submission keeps the typed draft.

Every feed save holds the permanent owner-only regular `<project>/inbox/feed.lock`, rereads the
latest feed, and keeps receipt-bound replies saved by other request writers. Lock ordering is
request then feed; saving never takes a request lock. Competing submitters or feed writers
report a busy error after two seconds. An absent inbox is created only under an existing
project root, without creating ancestors; a linked or non-directory inbox is refused. Saving
does not remove the lock file. The inbox was already reserved by older project versions:
copies exclude it, and ordinary deletion removes it with the other records. A root-level
`feed.lock` remains the person's app content, including during copying and deletion. Stable
lock identity is guaranteed during normal feed operations only;
coordinating concurrent project deletion, recreation and copying with these identities remains
the separate project-lifecycle change.

## Newer files

Craft Anything does not migrate newer files backward when reading them. What happens when saving
depends on the format. `craft.json` and `config.toml` are still read as far as their fields are known,
so the person can see their project or keep their settings; every save returns a `ToolError` that
says to update Craft Anything. A newer `craft.json` whose fields can't be read at all is refused the
same way, and a newer `config.toml` that can't be read gives defaults without touching the file.
A newer `.cany` is refused outright: its evidence layout may have changed in ways we can't
see.

The API builder skips newer transcripts when resuming and leaves the file in place. If a fresh
build later saves a transcript to the same path, it replaces the existing file.

A file that can't be parsed is not "newer": `config.toml` is set aside as `config.toml.broken` and
defaults are used; an unreadable `craft.json` gives a plain-English error when opened and is left
out of the project list.

## Adding a migration step

1. Bump the version constant (`MANIFEST_VERSION`, `SETTINGS_VERSION` or `FORMAT_VERSION`).
2. Append one function to the matching steps list (`MANIFEST_STEPS`, `SETTINGS_STEPS`,
   `FORMAT_STEPS`). It takes the raw document from version n to n + 1: rename, move or fill keys.
   Return `Err` with a plain-English reason when it can't. A compile-time assertion fails if the
   list and the constant disagree.
3. Add a test that reads a literal sample of the old file (keep the existing samples; old files
   must keep loading forever).
4. For `craft.json`, `inbox/build-progress.json`, `mechanics.json`, `self-test.json` and `craft-pseudocode-export.json`, run `cargo xtask schemas` and commit `docs/schemas/`.
   `cargo xtask schemas --check` (and an engine test) fail when the published schema is stale.
