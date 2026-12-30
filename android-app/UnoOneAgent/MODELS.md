<!-- UnoOne Mobile public edition. Modified for source publication. See root NOTICE.md. -->
# Models

**Public source edition.** The two bundled files referenced by the internal beta are absent. Without the recall table the app falls back to basic recall. Voice packs requiring the eSpeak archive cannot complete installation. Do not bypass file verification. See [the component guide](../../NOTICE.md).

## Phone checklist

The signed APKs use arm64-v8a and require Android 9 or newer. Gemma 4 E2B has an 8 GB RAM minimum and a 12 GB recommendation. Free space for the APK, staging, voice packs and verification is additional to the model size. Check **Model status** for live device checks.

1. Connect to unmetered Wi-Fi. On Home, choose **Automatic model setup** when offered. A separate prompt asks before a metered transfer.
2. Check **Model status** for installation and activation. If a transfer is interrupted, review the retained download before retrying. A staged file may need a new approval.
3. Open **Settings → Appearance & voice → Manage offline languages** to review verification. Reopen the app on an unmetered connection after automatic voice setup pauses. Keep existing app data intact.

## Not enough storage

This section comes from reading the code. It has not been checked on a phone.

**What you see.** The app checks free storage before it starts and again during the transfer.

| When | Message |
|---|---|
| Before the download, from **Automatic model setup** | `Download paused. INSUFFICIENT_STORAGE` |
| Before the download, from **Model status** | The Device Check shows `Hardware preflight: INSUFFICIENT_STORAGE`, and **Accept manual risk** is disabled |
| During the download | `Install failed: Download cancelled or policy revoked; partial data preserved for resume` |
| A write fails because storage is full | `Install failed: Download interrupted while downloading` and the file name, after some retries |

The last two messages can have other causes, such as an expired approval or a lost connection. Check free storage first.

**How much is needed.** The check asks for the download size, the installed size and 1 GiB of reserve. For an invented 2,000 MB model with one file, that is 2,000 + 2,000 + 1,074 = about 5,074 MB free. The check does not subtract what has already been downloaded, so the same amount must still be free near the end. For this example, start with about 7,100 MB.

**What to do.**

1. Open Android **Settings → Storage** and look at the free space. The name can vary by phone. **Storage used** in **Model status** is only what UnoOne's models take.
2. Free space with your own photos, videos, downloads or unused apps. Do not clear UnoOne's app data, uninstall UnoOne or select **Uninstall** on a model you want to keep. Those remove models.
3. Return to **Model status** and start the same download again. Approve it again if the app asks. The transfer continues from the saved part.

**Your current model stays.** A download goes to its own partial folder. The active model changes only after the new one is complete, verified and activated, so a failed or paused download does not replace it.

Code: `AndroidModelAdmission.probe` reads the free space, `ManualAdmission.assess` compares it, and `ModelInstaller` and `ModelBundleStore` keep the partial and active files apart.

## Brain

| Profile | Runtime | Size | Where to get it |
|---|---|---|---|
| Gemma 4 E2B (default) | LiteRT-LM | 2,588 MB | in-app: Settings → Model status → download |
| GUI-Owl 1.5 4B (experimental, optional) | llama.cpp (pinned) | ~2,951 MB (decoder + projector) | `mradermacher/GUI-Owl-1.5-4B-Instruct-GGUF`: `GUI-Owl-1.5-4B-Instruct.Q4_K_M.gguf` + `GUI-Owl-1.5-4B-Instruct.mmproj-Q8_0.gguf` |

Place GUI-Owl files under
`Android/data/com.unoone.agent/files/models/brain/gui-owl-1.5-4b-instruct-gguf/`, then refresh the
Models screen. UnoOne refuses to activate a model it cannot verify.

## Speech packs (sherpa-onnx)

English ASR, English wake word and English TTS are the baseline. Hindi, Bengali, Tamil, Telugu,
Kannada and Malayalam are supported. Assamese, Marathi, Gujarati, Punjabi, Odia and Urdu are marked
"planned" and have no packs yet — that is expected.

## Verification

Every artifact is SHA-256 checked against a pinned manifest before activation, and activation itself
requires an explicit, time-boxed approval (24 hours). When the approval lapses, the app keeps the
files and asks you to approve again.

## Licences

- Gemma: Gemma Terms of Use (Google).
- GUI-Owl: declared MIT on the model card, Apache-2.0 in the GGUF metadata — unresolved; no
  commercial-clearance claim.
- Speech packs and sherpa-onnx runtime: Apache-2.0.

See `THIRD_PARTY_NOTICES.md`.
