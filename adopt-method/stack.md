# Research the stack (no fixed tables)

Tool tables go stale and bias the analysis. This procedure runs for each project.

1. **Detect** from repository files (dependency manifests, framework configuration,
   migration folders) and imports. From connection settings, note only the engine and
   the environment; do not read credentials. Confirm with the owner.
2. **For each part of the stack, look up the current official documentation, if the
   stack offers it,** only for the pieces the owner chose (a project that did not adopt
   mutation testing does not need its tool):
   - official or recognized style guide;
   - recommended project structure;
   - linter and type checker;
   - test runner, coverage and coverage of the change;
   - mutation testing;
   - complexity per function;
   - module boundary checks;
   - dependency, vulnerability and secret scanning;
   - migration tool and its known limits (locking, transactional or non-transactional
     schema changes, rename detection);
   - version support policy (end of life).
3. **Record** each tool with: name, current version, verification date, official URL
   and maintenance signal (latest release). Unverified items are labeled.
4. **Prefer** what the language or framework already solves over a new dependency.
5. **Apply the dependency policy** (`templates/dependencies.md`) if adopted.
6. **Compare with what the project already uses:** if an existing tool works, keep it
   even if a newer one exists.
