# Public source verification

[Code checked](https://github.com/inbharatai/UnoOne-Mobile/commit/5f63b8df0cf1439ce73c6919a8e42e3d4949d788) · 30 December 2026 · Local Linux build on WSL2

The public repository can be cloned without an account. The Android build was checked against the exported Git tree on a host with the SDK and dependencies already cached. The first download of all toolchains on a new machine still needs testing.

## Results

| Check | Result |
| --- | --- |
| Developer build | `:app:assembleDebug` completed. Android signature verification and 16 KB ZIP alignment passed. |
| Package | `com.unoone.agent` · Android 9+ · arm64-v8a · development signing only |
| Debug JVM tests | 2,369 passed across 11 modules, 14 skipped, zero failures. |
| Memory | The continuity and restart tests passed with the optional recall table missing. The public fallback requires all content words and at least two different terms. It only suggests matches for a direct recall question. |
| Vault | The public JNI implementation matched the independent Bouncy Castle reference using synthetic input. This is a compatibility test. |
| Repository | The source and media were checked for local references, packaging exclusions and selected credential patterns. No scanner can establish the absence of all private information. |

The public tree omits the original workspace’s interoperability fixtures and a separately distributed vector table. The corresponding tests explicitly report skips. Tests using local, synthetic inputs still run. The [earlier S1 device report](android-app/UnoOneAgent/docs/BETA.md) covers a different build and different resources.

| Module | Passed | Skipped |
| --- | ---: | ---: |
| App | 1,329 | 2 |
| Core | 549 | 0 |
| Language packs | 5 | 0 |
| Local brain | 97 | 0 |
| Model manager | 57 | 0 |
| Observability | 6 | 0 |
| Phone control | 18 | 0 |
| Skills | 23 | 0 |
| Storage | 84 | 0 |
| Vault | 31 | 12 |
| Voice | 170 | 0 |

## Reproduce locally

Check the [build guide](android-app/UnoOneAgent/BUILDING.md) first. The following commands assume provisioned dependencies, a Linux host, JDK 21, the SDK variables in the guide and the pinned Rust toolchain. Start at the repository root.

```bash
python3 tools/check_project.py
cargo +1.99.0 check --offline --locked
cd android-app/UnoOneAgent
./gradlew --offline --no-parallel --max-workers=2 :app:assembleDebug
./gradlew --offline --no-parallel --max-workers=2 \
  :core:testDebugUnitTest :vault:testDebugUnitTest :app:testDebugUnitTest \
  :languagepacks:testDebugUnitTest :modelmanager:testDebugUnitTest \
  :observability:testDebugUnitTest :skills:testDebugUnitTest :storage:testDebugUnitTest \
  :voice:testDebugUnitTest :phonecontrol:testDebugUnitTest :localbrain:testDebugUnitTest
```

Read each module’s `build/reports/tests/testDebugUnitTest/index.html` for results. A smaller check using Python 3.10+, the Android SDK and JDK is available via `bash tools/check_android.sh` from the repository root. The [hosted workflow](https://github.com/inbharatai/UnoOne-Mobile/actions/workflows/checks.yml) covers the repository and core suite only. The table above records local execution. Use the workflow link for the current hosted result.

## Running the core tests from a standalone checkout

The first hosted test run exposed a gap in the original local verification. Four test classes searched parent directories for data. A local checkout could silently reuse files from a larger workspace, while a standalone runner failed 17 tests.

[Core test resources](android-app/UnoOneAgent/core/src/test/resources/fixtures) now include the synthetic model admission cases, 60 authored privacy examples with their expected decisions and metrics, and 14 personal contract records with 35 negative cases. The tests load them from the test classpath. The examples are fictional. Never follow sample links or use any sample contact details. The results measure regression coverage on those examples only.

To run from a fresh clone without Gradle reusing test outputs, follow the SDK setup in the build guide and run `bash tools/check_android.sh --no-build-cache --rerun-tasks`. Expect 549 tests with no skips. No parent workspace, model, account or phone is required.

## What still needs a device

Use a fresh compatible test phone for initial setup, interrupted downloads, voice packs, permissions, low storage, process restarts, reminder timing and an upgrade. Test notification delivery separately from any optional external copy. Never treat a local test result or a prepared draft as proof of a delivered message.

[Report a reproducible bug](https://github.com/inbharatai/UnoOne-Mobile/issues/new?template=bug.yml) · [Report a vulnerability privately](SECURITY.md)
