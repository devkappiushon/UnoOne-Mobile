<!-- UnoOne Mobile public edition. Modified for source publication. See root NOTICE.md. -->
<div align="center">

<img src="brand/header.svg" width="100%" alt="UnoOne Mobile by InBharat AI — Voice, memory and reminders on Android" />

**An Android assistant that runs on your phone.** Ask by voice or text, save a detail for later and turn a conversation into a reminder.

[![UnoOne Mobile Community License 1.0](brand/license.svg)](LICENSE)

[Getting started](https://github.com/inbharatai/UnoOne-Mobile/wiki/Getting-started) · [Watch the tour](android-app/UnoOneAgent/docs/media/tour.mp4) · [Build from source](android-app/UnoOneAgent/BUILDING.md) · [Wiki](https://github.com/inbharatai/UnoOne-Mobile/wiki) · [Report a bug](https://github.com/inbharatai/UnoOne-Mobile/issues/new?template=bug.yml) · [Contribute](CONTRIBUTING.md)

</div>

> **Public source preview** · Android 9+ · 64-bit ARM
>
> You can build and test UnoOne today. The official beta APK is still in device testing. To hear when it ships, choose **Watch → Custom → Releases** on this repository.

## A conversation you can come back to

| [![A question about photosynthesis with a playback control](android-app/UnoOneAgent/docs/media/chat.png)](android-app/UnoOneAgent/docs/media/chat.png) | [![A shopping list saved from a conversation](android-app/UnoOneAgent/docs/media/notes.png)](android-app/UnoOneAgent/docs/media/notes.png) | [![Menu for conversations, notes and reminders](android-app/UnoOneAgent/docs/media/library.png)](android-app/UnoOneAgent/docs/media/library.png) | [![Gemma 4 E2B model size and memory requirements](android-app/UnoOneAgent/docs/media/models.png)](android-app/UnoOneAgent/docs/media/models.png) |
| :---: | :---: | :---: | :---: |
| **Ask and listen** | **Save a note** | **Find it later** | **Check your phone** |

| Try saying or typing | How to check the result |
| --- | --- |
| “Remember that my bicycle is teal.” | Start a new conversation. Ask “What color is my bicycle?” |
| “Remind me in two minutes to water the basil.” | Check **Reminders**, return to the Android home screen and look for the notification. [Try the two-minute test](https://github.com/inbharatai/UnoOne-Mobile/wiki/The-two-minute-reminder-test). |
| “What’s on my calendar today?” | Grant read access if you want to include your agenda. Compare the answer with a test event. |
| “Tell me a short story about a lighthouse.” | With a compatible voice, tap **Read last reply**. Speech plays in short parts. Tap **Stop** to interrupt. |

### Watch the walkthroughs

| [![Your first conversation](android-app/UnoOneAgent/docs/media/tour.png)](android-app/UnoOneAgent/docs/media/tour.mp4) | [![Reminders to WhatsApp](android-app/UnoOneAgent/docs/media/reminders.png)](android-app/UnoOneAgent/docs/media/reminders.mp4) | [![Opening Calculator](android-app/UnoOneAgent/docs/media/device.png)](android-app/UnoOneAgent/docs/media/device.mp4) |
| :---: | :---: | :---: |
| [Your first conversation · 30 s](android-app/UnoOneAgent/docs/media/tour.mp4) | [Reminders to WhatsApp · 36 s](android-app/UnoOneAgent/docs/media/reminders.mp4) | [Opening Calculator · 10 s](android-app/UnoOneAgent/docs/media/device.mp4) |

The screenshots and silent clips show an earlier development build. The WhatsApp guide uses illustrations. The Calculator recording was retimed and its history hidden. [Read the transcripts](android-app/UnoOneAgent/docs/GUIDES.md) or open the [offline player](android-app/UnoOneAgent/docs/watch.html) in a browser after cloning.

## Will it run on my phone?

You can start without an UnoOne account. The default model, Gemma 4 E2B, runs on the phone after a separate **2.6 GB** download. It requires at least **8 GB RAM**. We recommend **12 GB**. Allow extra space for staging and voice packs. [Check device requirements](android-app/UnoOneAgent/MODELS.md) · [Troubleshoot setup](https://github.com/inbharatai/UnoOne-Mobile/wiki/Troubleshooting)

| Area | What stays local and what needs permission |
| --- | --- |
| Conversations and memory | Chat, notes, saved facts and reminders use local storage. The public build supports basic recall with a small English synonym list. |
| Voice | Verified compatible packs can work offline. Packs that need the omitted eSpeak archive cannot finish installing in this checkout. |
| Calendar and Gmail | Calendar questions use read access. Mail uses read-only IMAP. Inbox connections, downloads and online lookups use the network. |
| WhatsApp | Review ordinary drafts and press **Send** yourself. The private Accessibility build can copy due titles and daily summaries to your own chat with separate approvals. QR pairing and incoming commands are unavailable. [How self-updates work](https://github.com/inbharatai/UnoOne-Mobile/wiki/Reminders-and-WhatsApp) |

[Privacy and permissions](android-app/UnoOneAgent/PRIVACY.md) · [Public build differences](NOTICE.md) · [Device checklist](android-app/UnoOneAgent/docs/BETA.md)

## Build and test

**Start with the repository check.** Git and Python 3.10+ are enough. It verifies local links, branding, packaging rules and the Gradle wrapper. No Android SDK or phone is needed.

```bash
git clone https://github.com/inbharatai/UnoOne-Mobile.git
cd UnoOne-Mobile
python3 tools/check_project.py
```

**Run the Android core tests.** On Linux or WSL2, [set up JDK 21 and Android SDK 35](android-app/UnoOneAgent/BUILDING.md#start-with-the-core-tests), then run this from the repository root. The first Gradle run downloads dependencies.

```bash
bash tools/check_android.sh
```

For a debug APK, follow the [native build instructions](android-app/UnoOneAgent/BUILDING.md#build-a-development-apk). Use a separate test phone. Stop at a signing conflict and keep the existing installation and data intact.

### What we’ve verified

| Build | Evidence | Still to check |
| --- | --- | --- |
| [Public checkout](TESTING.md) | The ARM64 debug APK built locally. **2,369 JVM tests passed**, 14 skipped and zero failed across 11 modules. | A clean toolchain setup, first download and a fresh device run. The public JNI adapter and optional resources differ from the internal build. |
| [Earlier development phone](android-app/UnoOneAgent/README.md#beta-status) | Saved memory survived an update. Two reminders fired. One approved WhatsApp copy was read. | An evening summary missed delivery during an Accessibility disconnect. Both daily slots need confirmation after the fix. |

[Reproduce the local checks](TESTING.md#reproduce-locally) · [GitHub Actions](https://github.com/inbharatai/UnoOne-Mobile/actions/workflows/checks.yml) · [Roadmap](ROADMAP.md)

## Make your first contribution

| If you like… | Pick a task | Start in |
| --- | --- | --- |
| Android reliability | [Test a reminder across midnight in India](https://github.com/inbharatai/UnoOne-Mobile/issues/3) | [Reminder scheduling](android-app/UnoOneAgent/app/src/main/java/com/unoone/agent/life) |
| Indian languages | [Translate the tour into Hindi](https://github.com/inbharatai/UnoOne-Mobile/issues/1) | [Video transcripts](android-app/UnoOneAgent/docs/GUIDES.md) |
| On-device models | [Help someone recover from low storage](https://github.com/inbharatai/UnoOne-Mobile/issues/2) | [Model manager](android-app/UnoOneAgent/modelmanager) |

[First issues](https://github.com/inbharatai/UnoOne-Mobile/labels/good%20first%20issue) · [Request a feature](https://github.com/inbharatai/UnoOne-Mobile/issues/new?template=feature.yml) · [Ask in Discussions](https://github.com/inbharatai/UnoOne-Mobile/discussions) · [Report a security issue privately](SECURITY.md)

## License and forks

The **[UnoOne Mobile Community License 1.0](LICENSE)** covers original project additions, artwork, root guides and the public JNI adapter. You can study, build, test, modify for personal or internal use, report bugs and send pull requests.

- **Sharing a development fork?** Mark it unofficial, link to this repository, identify your changes and keep the applicable notices. [Copy a sample fork notice](NOTICE.md).
- **Distributing a product?** Get written permission before redistributing builds, offering a hosted service or shipping a renamed product containing community-licensed material.
- **Working on existing Android code?** Its [Apache 2.0 license](android-app/UnoOneAgent/LICENSE) still applies. Dependencies and other upstream components keep their own terms. [Check the scope of each license](NOTICE.md).

[InBharat AI](https://github.com/inbharatai) · [Brand assets](brand/README.md) · [Get help](SUPPORT.md) · [Community standards](CODE_OF_CONDUCT.md) · [License FAQ](https://github.com/inbharatai/UnoOne-Mobile/wiki/License-and-contributions)
