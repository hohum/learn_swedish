# Swedish Keys

A native Rust GTK4/libadwaita app for learning the Swedish PC keyboard on
Ubuntu GNOME and Windows. The interface is English, with Swedish names beside each prompt.
No word associations are used.

The default window is **900 × 600 logical pixels**, designed to sit comfortably
on a 1366 × 768 desktop without maximizing, leaving room for desktop panels.
Practice and input are on the left;
the bilingual follow-along text is on the right, with compact settings below.
The window remains resizable, with scrolling available for smaller work areas
or larger system text/scaling settings.

## Phase 1

- **Level 1:** untimed. **Automatic next** is on by default: a correct answer
  plays feedback and a randomly selected next-card announcement before advancing.
  Turn it off to keep each correct answer on screen until you press **Next**.
  You can also skip a card, replay its Swedish name, or restart the set.
- Practice the 29-letter alphabet (A–Z, Å, Ä, Ö), digits 0–9, or 39 symbols
  and whitespace characters used in Linux administration and programming.
- Every session shuffles the selected set, showing each character once.
  Restarting or switching sets creates a fresh shuffle.
- **Everything** is the default practice set, mixing letters, numbers and symbols.
- Large symbol, Swedish name hints, and Swedish-layout key combinations.
  **Show English hints** is off by default; enable it to reveal the English
  name below the symbol and English translations in **Listen & follow**.
  Toggling it also updates the current transcript without interrupting speech.
- Offline neural Swedish speech from prepared **Azure Sofie** recordings,
  or the alternative Piper **NST** and **Alma** voices.
  A complete Azure library takes precedence over Piper; Sofie is then used
  consistently. With Piper, a voice is picked randomly for each prompt or answer
  sequence. The typed character and its feedback always use the same voice.
  The app speaks both the displayed prompt and what you type, even for wrong
  answers. These have separate checkboxes; **Replay Swedish** always repeats
  the displayed prompt.
- After each answer, one of 16 positive or 16 encouraging retry phrases is
  selected at random, such as **Bra jobbat! / Good job!** or
  **Försök igen. / Try again.** The typed character is spoken first.
  Informal examples include **Grymt! / Awesome!**, **Klockrent! / Spot on!**,
  **Där satt den! / You nailed it!**, and **Hoppsan! / Oops!**
- Everything spoken is shown in Swedish and English in **Listen & follow**.
  Swedish words are highlighted as they are spoken, using Azure's word boundaries
  or Piper's phoneme alignments and the actual audio playback clock.
- Session-only correct, skipped, and mistake counts. Restarting or changing the
  practice set resets them; nothing is saved.

Levels 2–10 (progressively faster practice) and microphone recognition are
**not implemented yet**. No microphone is opened. Keyboard practice runs offline
with prepared recordings.

## Story adventure

At startup, choose **Välj ditt eget äventyr / Choose your own adventure** to open
**En lagom äventyrlig lördag**
("A moderately adventurous Saturday"). You are the husband; your Swedish-speaking
wife helps you find the words. Every outing starts at home and returns home:

- **Cleaning day & the shared laundry (*tvättstuga*):** washing dishes, clearing
  clutter, battling a prehistoric electronic laundry-booking terminal and crude
  blue LCD washer/dryer menus, vacuuming-before-mopping arguments,
  passive-aggressive apologies, lint filters one and two, and warm-sheets
  reconciliation.
- **The woods:** rain gear, muddy paths, a dog walker, unfamiliar berries,
  a toilet stop and a rainy walk home.
- **Willys:** a shopping list, kilos versus individual items, finding the dairy
  aisle, choosing milk, sold-out bread, a lost phone, bags and receipts.
- **IKEA by car:** staying calm in traffic, a police check, parking signs,
  furniture measurements, warehouse directions, toilets and loading safely.
- **Gothenburg by train:** tickets, delays, a cancelled train and replacement
  bus, ordering fika, sharing a café table, a toilet code and the journey home.
- **Swimming:** picked at random: the naturist beach, with sunscreen, a familiar
  neighbour and sausages; an ordinary beach, with jellyfish and dill ice cream; or a
  winter sauna, a hole in the ice and fika.
- **The dentist:** booking a time, a filling, small talk with your mouth open, and
  a sale on extra teeth.
- **The flying club:** a joy flight in a 1970s Cessna 172 on a windy day, with a
  pilot who looks fifteen, and a landing to remember.
- **A drive in the country:** an Australian licence, the wrong side of the car, the
  wrong side of the road, giving way to the right, a breakdown, a tow truck and a
  mechanic who listens to engines.
- **Dinner at the summer house:** your wife's parents, a toast, a joke about
  gluten-free bread that nobody else finds funny, and a small dog with an
  unfortunate name and unusual tricks.

The last five rarely go the same way twice. Random twists send them down different
routes, some with their own ending: a dog runs off with your trousers, the sauna door
freezes shut, the power goes out in the middle of a filling, the Cessna comes down in
a lake or a heap of manure, the head gasket blows, a moose licks the car clean, or
your father-in-law opens a tin of fermented herring.

The expanded adventure spans 577 unique pages — including 64 randomized
leaving-home combinations (from dead phone batteries, coffee stains and deceptive
sunshine to snapped shoelaces, hallway rubbish bags and missing glasses), all
ten Saturday activities (the three by car share one choice on the main page), spontaneous
encounters where you explain in varied ways that your Swedish is still shaky and
offer to practise if they aren't rushed (or switch to English if they are, with
every participant's phrasing randomized across `<alt>` variants), 363 randomized
route encounters, and 64 randomized returning-home and Saturday-evening
combinations (without repeating seen scenarios). At Willys, you might buy
three ripe pears, hunt for wholegrain mustard, or pick a substitute for sold-out
halloumi. The woods, IKEA and Gothenburg have their own surprises, from a
dog shaking water everywhere to a tram announcement that catches you out.

Each illustrated page contains Swedish narration, dialogue and a question with
multiple responses. Click a response, enter **1–N**, or type the complete Swedish
response and press **Enter**. Case and final `.?!` do not matter; Swedish spelling
and accents still do. You can change your selected answer directly at any time
without redoing the page — picking another option plays only that exchange, and
**Try again** restores the full page text without re-reading the whole page aloud.
**Continue** follows the chosen route after a valid answer, while the header bar's
**Page navigator** (`‹`, **1 / N** searchable page & variant jumper, `›`) lets you
step back/forward or jump directly to any page in the story.
Nothing records microphone audio, and typed answers are never sent to Azure.
Progress is session-only. **New outing** appears when you get home and takes
you straight back to the destination choice. **Restart book** returns to the
beginning. Both draw different encounters from the previous run in that window.

The silent start menu also offers **Tangentbordsövning / Keyboard practice**.
Choose **Meny / Menu** in either activity to return to the start menu; opening an
activity again starts a fresh session.

**Show English hints** is off by default. Turn it on to see three lines for
story dialogue, responses and feedback. The second line is literal English in
italics, and the third is natural English.

Först efteråt gick det upp för mig vad hon menade.<br>
*Only afterwards went it up for me what she meant.*<br>
I didn't realize what she meant until later.

The literal line follows Swedish word order and shows how compound words fit
together. For example, `rain-jacket-the` shows the parts of `regnjackan`,
including the definite ending.

**Read aloud** reads the page, its question and all
four options, then reads your selected response and the reply. Responses are
locked during speech; turn off Read aloud to stop playback and read at your own
pace. Press **Space** to pause or resume speech in progress (and type spaces
normally once speech finishes), **Left Arrow** to repeat the current sentence,
or **Up/Down Arrow** to show or hide the English hints. With **Pause after each
sentence** on (the default), speech stops at each sentence boundary until you
press **Right Arrow** for the next sentence. Use **Skip** (`Ctrl+→`) to skip the
current question without answering. Replay repeats the current page or feedback.
Some pages are drawn at random, and so are whole little storylines on the way
out, on the way home and in the middle of an outing. On those pages **Slumpa om ·
Choose again** swaps the page for another one from the same set. The app
remembers which drawn pages you have seen, even after you close it, so you get
every one before any comes back.
Highlighting uses measured word timings (with anchored fallback across numbers
and symbols), underscores the matching literal English word(s) when **Show
English hints** is enabled, and automatically scrolls both the story passage and
the choice list as you follow along, with a large spinner in the center of the window whenever uncached
audio is being fetched from Azure.
With live speech, **Mattias** reads your lines and the narration, and **Sofie**
reads your wife's lines at her default pitch and speed. Guests draw from
**Hillevi**, **Sofie**, and **Mattias** as their roles allow. Sofie can play
guests at different pitches and speeds from your wife. Each guest keeps their
delivery through the outing. Opening a story, restarting it, or starting a new
outing draws from three casts, so returning to a cast can reuse its saved audio.

Location illustrations are image files kept with the story, in a folder with the
same name as its XML file: `stories/my-story.xml` uses `stories/my-story/<scene>.png`
(or `.jpg`). A page can also have its own picture, `<page-id>.jpg`, and a `local/`
subfolder holds private pictures that git and the release scripts skip. The
book's AI-generated page pictures are in its story pack, not in git. Replace or
add images there without recompiling; a page whose scene
has no image is shown without one. Click a picture to enlarge it to the whole
window; click again or press **Esc** to close it.

### A second story: the working week

**En lagom intelligent arbetsvecka** ("A moderately intelligent working week") teaches
workplace Swedish and OpenShift AI together. You start at an invented company in
Gothenburg, where your wife is your instructor. Choose it from the **Stories** menu.
Pick one day, or carry on from Monday to Friday:

- **Monday:** pods, services, routes, limits, permissions and pods that will not start.
- **Tuesday:** workbenches, connections, images, model formats, serving runtimes,
  deployment modes, tokens and health checks.
- **Wednesday:** how a language model works, the KV cache, context, batching, several GPUs,
  compression, evaluation, drift and bias.
- **Thursday:** pipelines, experiments, simple apps, RAG, agents with MCP tools, guardrails
  and streaming.
- **Friday:** a troubleshooting mock exam, without help from your wife.

One project runs through the week: Fatima's forecast of how many buns the office needs. Your
wife explains each idea with something from everyday life, then asks what would happen if
you changed it, and says why a wrong answer is wrong. From Tuesday, each day opens with a quiz
about the days before, drawn at random, and every day ends with a recap. Turn on
**Show English hints** the first time through: a new idea in a new language is twice the work.
In between come fika, the wrong coffee mug, *du*, consensus meetings, the union, *vab*, pea soup
on Thursday and very restrained praise. The story has 112 pages.

The questions follow the topics of Red Hat's
[EX267 objectives](https://www.redhat.com/en/services/training/ex267-red-hat-certified-developer-in-ai)
as published on 1 January 2027 (OpenShift AI 3.5). The story teaches the ideas; the exam is
hands-on. So each day also has a lab, with setup instructions, starter files, broken things to
mend and a script that checks your work: start with [labs/ex267](labs/ex267/README.md).
This is unofficial and not affiliated with Red Hat.

### Story packs

The app and its stories are released separately. A story comes as a **story
pack**, `story-<name>-<release>.zip`, and the same file works on Windows and
Ubuntu. Download it from the story's
[GitHub release](https://github.com/hohum/learn_swedish/releases) and choose
**Stories › Install story pack…** in the story window. Do not unzip it yourself.
The story is installed for your user, in `%LOCALAPPDATA%\learn-swedish\stories`
on Windows or `~/.local/share/learn-swedish/stories` on Ubuntu. To update it,
install the newer pack the same way; your private `local/` pictures are kept.
The **Stories** menu shows each story's release next to its subtitle.

To make a pack, raise `release="…"` on the story's `<story>` element, then run
`python scripts/build_story_pack.py`. The pack and its `.sha256` are written to
`dist`; publish them in a release tagged `story/<name>/<release>`. App releases
(`vX.Y.Z`) no longer include stories, so a story change never needs a new app
release, and an app release never re-ships the pictures.

### Custom XML stories (no recompilation needed)

Story adventure books are plain UTF-8 XML files loaded dynamically at runtime —
no story text or story filename is compiled into the binary. At startup, the
reader scans `stories/` and the installed-stories folders for `.xml` books (such as
[stories/en-lagom-aventyrlig-lordag.xml](stories/en-lagom-aventyrlig-lordag.xml))
and loads the first one it finds.

To read any other story formatted according to the XML specification without
recompiling the app:

- Click **Stories** in the story window's top-left header bar to switch directly
  to any `.xml` story in `stories/` (or choose **Open external XML file…** for a
  file elsewhere), or
- Launch the app with a story path on the command line:
  ```sh
  learn-swedish path/to/story.xml
  # or: learn-swedish --story path/to/story.xml
  ```
- You can also set `LEARN_SWEDISH_STORY=/path/to/story.xml` to override the
  default startup book.

Every loaded file is checked before replacing the current session (cast voices,
2–8 distinct choices per page, acyclic paths reaching `"done"`, and optional
randomized encounter pools). Authoring rules, element reference, and a minimal
two-choice example (`fika.xml`) are documented in
[docs/story-xml-spec.md](docs/story-xml-spec.md), with an accompanying W3C XML
Schema at [stories/story-v1.xsd](stories/story-v1.xsd).

### Live adventure speech (Azure API key required)

Story adventure audio is synthesized online on demand — **you need your own
Microsoft Azure Speech API key** to hear the story read aloud. No API key or
story audio is bundled in the app. Without a key (or after choosing **Azure
Speech → Turn off speech**), the story still works in silent text mode, and
**Keyboard practice** continues to work completely offline with the
included keyboard voices.

1. **Create an Azure Speech resource and copy your region and key:**
   - Sign in to the [Azure Portal](https://portal.azure.com/) and create a
     **Speech** resource (**Create a resource → Azure AI services → Speech**).
     The **Free F0** pricing tier works well for story practice.
   - Open your resource's **Keys and Endpoint** page and copy:
     - **Location/Region** — the lowercase region code such as `swedencentral`
       or `australiaeast` (not the full endpoint URL).
     - **KEY 1** — your Azure Speech API key.

2. **Install the Python Azure Speech SDK once** (not needed with the Windows
   installer, which includes Python and the SDK):
   - **Ubuntu or WSL** (if you already set up `azure-env` for keyboard speech,
     the app finds it automatically):
     ```sh
     azure_env="${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish/azure-env"
     python3 -m venv "$azure_env"
     "$azure_env/bin/python" -m pip install azure-cognitiveservices-speech==1.53.0
     ```
   - **Windows 11 built from source** (install [Python for Windows](https://www.python.org/downloads/windows/),
     then run once in PowerShell):
     ```powershell
     $azureEnv = Join-Path $env:LOCALAPPDATA 'learn-swedish\azure-env'
     py -m venv $azureEnv
     & (Join-Path $azureEnv 'Scripts\python.exe') -m pip install azure-cognitiveservices-speech==1.53.0
     ```
   - Set `AZURE_SPEECH_PYTHON` to the full path of your Python executable if you
     keep the SDK in a different environment; this also overrides the Python
     bundled with the Windows installer.

3. **Add your Azure key in the app:**
   - Open **Välj ditt eget äventyr / Choose your own adventure**, click **Azure
     Speech** in the top-right header bar, enter your **Resource region** and
     paste **KEY 1** into **Speech key**, then click **Use live speech**.
   - **Remember key on this computer** is checked by default: your region and
     F0/Speech key are saved locally in your user config folder and live speech
     defaults to enabled automatically on future launches (use **Forget saved
     key** to erase it from disk, or uncheck the box for a single-session key).
   - Alternatively, set `SPEECH_REGION` and `SPEECH_KEY` in the environment that
     launches the app.
   - Synthesized story lines and their word timings are stored in a persistent
     local **TTS cache** across sessions (with a clip count and **Clear TTS
     cache** button in **Azure Speech**), so repeated lines and pages play
     immediately without consuming F0 requests, while new requests are capped at
     20 per minute ([Azure Speech F0 quotas](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits)).

## Download and install on Windows 11

Download `learn-swedish-0.13.3-windows-x64-setup.exe` from
[the v0.13.3 release](https://github.com/hohum/learn_swedish/releases/tag/v0.13.3)
and run it. It installs for your account only, into
`%LOCALAPPDATA%\Programs\Learn Swedish`, and adds **Learn Swedish** to the
Start menu. No WSL, administrator access, Rust, Python or separate GTK install
is needed. Running a newer installer upgrades in place; remove the app from
**Settings › Apps › Installed apps**. Your stories, saved Azure key and speech
cache in `%LOCALAPPDATA%\learn-swedish` are kept on upgrade and uninstall.
Add the Swedish keyboard in Windows language settings and use **Windows+Space**
to select it. The installer is not code-signed, so SmartScreen may ask you to
choose **More info › Run anyway**. It contains the app, the offline voices
for **Keyboard practice** (see the Azure terms note under Ubuntu below), and a
private Python with the Azure Speech SDK for story read-aloud. Stories are
separate downloads; see **Story packs** above. Story read-aloud still needs
your own Azure key; see **Live adventure speech** above.

### Build the Windows installer

Install [Inno Setup](https://jrsoftware.org/isdl.php) 6 or 7 (the per-user
install is fine; set `ISCC` to `ISCC.exe`'s path if it is elsewhere) and the
[Visual C++ x64 runtime](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist),
whose DLLs the build ships next to the bundled Python. Then run these commands
in **MSYS2 UCRT64** on Windows:

```sh
mkdir -p dist
[ -f dist/learn-swedish-speech-0.2.0.tar.gz ] || curl -L -o dist/learn-swedish-speech-0.2.0.tar.gz https://github.com/hohum/learn_swedish/releases/download/v0.2.0/learn-swedish-speech-0.2.0.tar.gz
pacman -S --needed mingw-w64-ucrt-x86_64-{rust,gcc,pkgconf,libadwaita,gst-plugins-base,gst-plugins-good,python-pip}
bash scripts/build_windows.sh
```

The build downloads the pinned Python embeddable package into `dist` and adds
the Speech SDK from the hash-locked
[scripts/requirements-azure-windows.txt](scripts/requirements-azure-windows.txt).
The installer is created in `dist`. It holds no stories; build those with
`python scripts/build_story_pack.py`. `THIRD-PARTY.txt` lists its bundled packages.

## Download and install on Ubuntu 26.04

Download the latest `.deb` from [GitHub Releases](https://github.com/hohum/learn_swedish/releases/latest).
The prebuilt downloads target **Ubuntu 26.04, Intel/AMD 64-bit**, not older
Ubuntu releases or ARM devices.

In the directory containing the download:

```sh
sudo apt install ./learn-swedish_0.13.0_ubuntu26.04_amd64.deb
learn-swedish
```

The package installs runtime dependencies and adds **Swedish Keys** to the app
launcher. It contains the app and the offline voices for **Keyboard practice**;
install stories from their story packs (see **Story packs** above). No Rust
compiler is needed.
Verify downloads with `sha256sum --ignore-missing -c SHA256SUMS` after downloading
your chosen files and their checksum file.

Recordings you prepared or installed earlier in `~/.local/share/learn-swedish/speech`
are used instead of the packaged ones. No Azure account, key, SDK or network
connection is needed for keyboard playback.

The app's MIT source license does not
grant rights to Microsoft-generated recordings or Piper models. Microsoft's
[Azure terms](https://www.microsoft.com/licensing/terms/productoffering/MicrosoftAzure/MCA)
expressly grant prebuilt-neural TTS output use rights to paid-tier customers;
the redistribution rights for these F0-generated recordings are not confirmed.
Their availability here is not a grant of rights or confirmation of Microsoft's
permission. Downloads contain no API keys, Python SDKs or voice models.
Confirm the terms applicable to your subscription before redistributing audio.

For private use on another computer, copy your existing
`~/.local/share/learn-swedish/speech` directory into the same location on that
computer, preserving its relative symlinks. No Azure key or SDK needs to be
copied. Close and relaunch the app after copying. If you use `XDG_DATA_HOME`,
use its `learn-swedish/speech` directory instead.

Alternatively, follow **Speech setup** below on the destination computer. For
the installed `.deb`, the one-time Azure commands are:

```sh
data="${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish"
python3 -m venv "$data/azure-env"
"$data/azure-env/bin/python" -m pip install -r /usr/share/learn-swedish/requirements-azure.txt
learn-swedish --prepare-azure-speech
```

The region defaults to `australiaeast`; set `SPEECH_REGION` to your own resource's
region if different. The API key is requested only at a hidden local terminal
prompt. For Piper setup, replace
`cargo run --locked -- --prepare-speech` below with
`learn-swedish --prepare-speech`.

## Build and run on Ubuntu

Install the native libraries, audio plugins, speech setup tools, and Rust build tools:

```sh
sudo apt update
sudo apt install build-essential pkg-config libgtk-4-dev libadwaita-1-dev libgstreamer1.0-dev gstreamer1.0-plugins-base gstreamer1.0-plugins-good python3-venv cargo rustc
rustc --version
```

Rust **1.92 or newer** is required. If your Ubuntu release packages an older
compiler, install the current stable toolchain through [rustup](https://rustup.rs/).
The bindings use GTK4 and libadwaita without opting into newer native APIs.

Complete the one-time **Speech setup** below, then from the project directory:

```sh
cargo run --locked
```

In **Settings → Keyboard → Input Sources**, add **Swedish** and select it using
GNOME's input-source switcher. Use the standard Swedish layout, not a Dvorak,
Apple, or “no dead keys” variant. The app does not change your system layout.

Click the input box if it loses focus, then type the displayed character.
Letters accept either case; punctuation must match exactly. Correct input
stays visible until the next card. With **Automatic next** on, the app waits for
the full answer/feedback/announcement sequence before advancing. Wrong input
also stays visible and is selected so that typing again replaces it; Backspace
or Delete can clear it without counting another attempt. Input is locked while
the app speaks a prompt, answer or feedback, so an early correction cannot cut
off the explanation. Early keystrokes are discarded, not saved for the next
card. If you type while it is speaking, speech pauses for one random Swedish
reminder: **Vänta lite**, **Ett ögonblick**, **Vänta en sekund**,
**Vänta lite grann** or **Bara en sekund**. Repeated keys do not queue more
reminders during the reminder itself. Afterwards, the interrupted phrase
restarts from the beginning in the same voice, followed by any remaining
feedback and next-card announcement. Input stays locked throughout.
Replay, Next and settings can still cancel speech; playback errors
also release the input lock. Moving to the next
card clears the input box. **Next / Skip** advances without a correct
answer and counts that card as skipped. **Finish** shows the session summary.
**Practice again** starts over.

### Swedish keyboard details

- `AltGr` means **Right Alt**, not Ctrl+Alt.
- `/` is **Shift+7**; `\` is **AltGr++** (Right Alt and the plus key).
- `|` is **AltGr+<** (the key between Left Shift and Z).
- `{ }` are **AltGr+7 / AltGr+0**; `[ ]` are **AltGr+8 / AltGr+9**.
- `~`, `^` and backtick use **dead keys**: press the hinted combination,
  release it, then press **Space** to commit the symbol.
- For the spacing acute accent `´` or diaeresis `¨`, press its key **twice**.
  On Ubuntu's Compose table, following these keys with Space produces an
  apostrophe or double quote instead.
- The visible `␣` prompt means press **Space**; it is not the literal `␣` character.

Input is checked as committed text rather than physical keycodes so that GTK's
input method handles Swedish characters, AltGr and dead-key composition.
This also means pasted text can answer a card; this is a learning aid, not a
typing examination. The app cannot verify which hardware layout you are using.
Tab and Enter remain available for normal GUI navigation.

### Speech setup

Speech setup records the fixed curriculum and feedback phrases once.
The Rust app plays the prepared WAV files through an audio-only GStreamer pipeline,
giving immediate feedback without loading a neural model for each key. On
GNOME and WSLg, its PulseAudio output also works through PipeWire's PulseAudio
compatibility service. Hover over the follow-along text to see the selected voice.

#### Recommended: Azure Sofie

Create an Azure Speech resource, preferably on the **Free F0** tier, and open
its **Keys and Endpoint** page. The resource region does not determine the
language: this setup explicitly uses **sv-SE-SofieNeural**.
Azure is only used during preparation; no cloud SDK, key or connection is
needed for subsequent GUI playback.

Run these commands in an **interactive Ubuntu terminal**, from the project directory:

```sh
data="${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish"
python3 -m venv "$data/azure-env"
"$data/azure-env/bin/python" -m pip install -r scripts/requirements-azure.txt
cargo run --locked -- --prepare-azure-speech
```

Close the app before preparing or updating its library. The resource region
defaults to **australiaeast** and is displayed, not requested at an input prompt.
For another region, run `export SPEECH_REGION=swedencentral` (using your resource's
region code) before the preparation command. This variable is only for the region,
never a key.
The only input prompt is for **KEY 1**: paste it there, then press Enter.
Nothing is echoed.
The key is used only in the preparation process's memory, not saved in files,
environment variables, command arguments or shell history. Do not paste it into
chat, code, screenshots or a shell command. Preparation refuses to fall back to
visible key input if a hidden terminal prompt is unavailable.

The command explains the fixed text that will be sent to Microsoft and prints
progress for each recording. It paces requests below F0's 20-per-minute limit;
allow several minutes for a fresh library of 125 phrases. Existing validated
Azure recordings are reused, so updating the previous 120-phrase library sends
only the five new wait phrases. The active bank is replaced only after the
complete updated library passes validation. Do not use the same resource for
other synthesis simultaneously. Check [Azure pricing](https://azure.microsoft.com/pricing/details/speech/)
and [quotas](https://learn.microsoft.com/azure/ai-services/speech-service/speech-services-quotas-and-limits)
for your tier. Requests can count against your allowance even if preparation
later fails.

Audio and measured word boundaries are validated before an atomic library
switch. Network, authentication, quota or alignment errors stop preparation
without changing the active library; no estimated word timings or silent Piper
fallback are used. Azure's normal punctuation is retained, independently of
the Piper punctuation workaround below. Hyphenated display words combine
their actual Azure sub-word intervals.
The audio result can arrive before Azure finishes delivering timing callbacks.
Preparation waits for completion and matching word events, including all parts
of hyphenated words, for up to ten seconds per phrase. Each utterance has its own
synthesizer, and callbacks are matched by result ID so delayed events cannot
contaminate another recording. Missing metadata fails explicitly, without
publishing partial recordings.
Azure can classify a spoken letter such as **D** as a punctuation event while
still providing its measured start and duration. Such events are retained when
their source-text span contains a letter or digit. Actual punctuation and
sentence-level events are ignored, so punctuation pauses are not highlighted
and sentence durations cannot replace word timings.

If one phrase repeatedly fails timing validation, inspect the actual service
events without regenerating the library:

```sh
"${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish/azure-env/bin/python" \
  -B scripts/diagnose_azure_speech.py
```

This sends only **Bokstaven D**, uses the same hidden key prompt, and observes
callbacks for ten seconds. Its JSON report contains the fixed text, word event
types, offsets, durations and synthesis result IDs, but no key or request headers.
No audio is saved and the app's active library is unchanged. Share only the JSON
report when troubleshooting, never the key.

Successful preparation selects **Sofie only**, not a random mixture with Piper.
Close and relaunch the GUI after preparation:

```sh
cargo run --locked
```

Generated libraries live under
`$XDG_DATA_HOME/learn-swedish/speech/azure-generation-*`, normally inside
`~/.local/share/learn-swedish`. The `speech/azure-sv-SE-SofieNeural` symlink selects
the complete active generation. Previous successful generations are retained.
A missing or damaged file in a selected Azure library produces a visible error,
not an unexpected switch to Piper. Re-run preparation when the curriculum changes.

#### Alternative: local Piper generation

Piper generation needs no Azure account, but its Swedish pronunciation has known
limitations even with natural-sounding voices. The original **sv_SE-nst-medium** voice is joined by
**sv_SE-alma-medium**, a Swedish female voice. There is no eSpeak fallback.
These voices are used only when no Azure library is selected.

Run these commands in Ubuntu, from the project directory:

```sh
data="${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish"
python3 -m venv "$data/piper-env"
"$data/piper-env/bin/python" -m pip install "piper-tts[alignment]==1.8.0"
mkdir -p "$data/voices"
"$data/piper-env/bin/python" -m piper.download_voices \
  --data-dir "$data/voices" sv_SE-nst-medium sv_SE-alma-medium
cargo run --locked -- --prepare-speech
```

Only package installation and downloading the two voice models need internet.
Generation and all subsequent playback are offline. Run `--prepare-speech`
again if the curriculum changes. A failed generation leaves previously prepared
audio unchanged; generated files are validated before replacing existing ones.
Models, the isolated Python environment and prepared audio live under
`$XDG_DATA_HOME/learn-swedish` (normally `~/.local/share/learn-swedish`),
not in the source tree. Python is only used for preparation; the GUI is Rust.
Setup patches the model in memory to expose phoneme durations; the downloaded
models remain unchanged. Each voice has its own audio directory and timings,
so changing voices never reuses the other voice's word boundaries. Each WAV has a JSON file containing measured word
intervals. Missing alignments, mismatched words and invalid intervals fail setup
explicitly rather than using estimated timing.
Sentence-ending punctuation is omitted from Piper's synthesis input to avoid
the voice's audible trailing-vowel artifact. Written punctuation, audio filenames
and highlighted words retain the original text; internal hyphens are unchanged.

#### Practice and playback

The app speaks the Swedish name (for example, “Bokstaven A” or “Snedstreck”),
not an associated word. If the prompt is A and you type B, it says “Bokstaven B”.
Uppercase/lowercase letters use the same name; digits and supported symbols are
also spoken, regardless of which practice set is selected. Unsupported characters
or multi-character pastes show a message instead of speaking an invented name.
Dead-key combinations are spoken only after committing the completed character.
After a correct answer, input remains locked until the next card.

**Speak each new symbol in Swedish** controls prompts;
**Speak my answers and feedback in Swedish** controls typed-character speech
followed by the randomly selected answer feedback. Both default to on.
**Pause after each sentence** is also on by default: press **Space** to pause
or resume speech in progress (Space types normally once speech finishes),
**Right Arrow** to play the next sentence after an automatic pause,
**Left Arrow** to repeat the current sentence, **Up/Down Arrow** to show or hide
the English hints, or use **Next / Skip**
(`Ctrl+→`) to skip the current card without answering.
Replay, typing another character, Next, switching sets, turning off a speech
checkbox and closing the window stop the entire current sequence. The bilingual
transcript remains readable after playback, with highlighting cleared.

**Automatic next** defaults to on. Correct answers play the typed character,
positive feedback, then one of ten next-card announcements (for example,
**Här kommer nästa. / Here comes the next one.** or
**Dags för nästa. / Time for the next one.**). All three use the same randomly
selected voice, with translations and synchronized highlighting. The next card
is shown only after playback finishes; its prompt is then spoken if enabled.
The last card finishes the session without announcing a nonexistent next card.
Wrong answers never advance automatically.

If answer speech is off, automatic advancement waits one second so your typed
answer and the written feedback are briefly visible; nothing is spoken.
Turning off automatic advancement, pressing Replay/Next, restarting, changing
sets, changing a speech toggle or closing the window cancels pending automatic
advancement. Turning the checkbox on after an already-completed answer does not
retroactively advance it. If audio fails, the card stays in place and the error
remains visible; use **Next** manually.

The ten next-card announcements are:

| Swedish | English |
| --- | --- |
| Här kommer nästa. | Here comes the next one. |
| Vi tar nästa. | Let's take the next one. |
| Dags för nästa. | Time for the next one. |
| Nu kommer nästa. | Now for the next one. |
| Nu går vi vidare. | Let's move on. |
| Redo för nästa? | Ready for the next one? |
| Vidare till nästa. | On to the next one. |
| Vi provar en till. | Let's try another one. |
| Här kommer en ny. | Here's a new one. |
| Vi fortsätter med nästa. | Let's carry on with the next one. |

Playback is asynchronous; rapid typing replaces the previous answer sequence
instead of building up a backlog. English translations remain visible while only
the spoken Swedish words are highlighted. Silence between words is not
highlighted. Missing audio/timing files, unavailable plugins, audio errors and
playback startup timeouts are shown in the window and logged to stderr;
keyboard practice remains usable. Check Ubuntu's output device and volume if
playback reports success but you cannot hear it.

Piper is an external [GPL-3.0-or-later engine](https://github.com/OHF-Voice/piper1-gpl).
The selected voice's [model card](https://huggingface.co/rhasspy/piper-voices/blob/main/sv/sv_SE/nst/medium/MODEL_CARD)
identifies NST's training dataset as CC0.
[Alma](https://huggingface.co/rhasspy/piper-voices/blob/main/sv/sv_SE/alma/medium/MODEL_CARD)
is by Daniel Nylander (yeagersthlm); its model weights are licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Alma is used here
without modifying the downloaded model. No engine or model is bundled in this project.

## Development

- [src/lesson.rs](src/lesson.rs): curriculum and manual lesson state, with no GUI dependencies.
- [src/adventure.rs](src/adventure.rs) & [src/adventure/xml.rs](src/adventure/xml.rs): zero-dependency Story XML v1.0 parser, graph/encounter validator, and dynamic book state.
- [src/story_ui.rs](src/story_ui.rs): Story adventure reader, scene images, and runtime **Open story…** and **Install story pack…**.
- [src/story_pack.rs](src/story_pack.rs): story pack installer (uncompressed zip reader with checksum and path checks).
- [scripts/build_story_pack.py](scripts/build_story_pack.py): builds a story's pack for Windows and Ubuntu.
- [src/main.rs](src/main.rs): native interface and input handling.
- [src/speech.rs](src/speech.rs): offline Azure/Piper preparation and asynchronous WAV playback.
- [src/speech/azure.rs](src/speech/azure.rs): on-demand casting, requests, and session cache.
- [stories/en-lagom-aventyrlig-lordag.xml](stories/en-lagom-aventyrlig-lordag.xml) & [stories/story-v1.xsd](stories/story-v1.xsd): exported choose-your-own-adventure book and W3C XML Schema.
- [stories/en-lagom-aventyrlig-lordag/](stories/en-lagom-aventyrlig-lordag/): that book's scene images.
- [stories/en-lagom-intelligent-arbetsvecka.xml](stories/en-lagom-intelligent-arbetsvecka.xml) & [its scene images](stories/en-lagom-intelligent-arbetsvecka/): the working week and OpenShift AI book.
- [docs/story-xml-spec.md](docs/story-xml-spec.md): Module 2 Story XML v1.0 specification and minimal example.
- [scripts/live_azure_speech.py](scripts/live_azure_speech.py): multi-voice Azure synthesis and timing extraction.
- [scripts/prepare_speech.py](scripts/prepare_speech.py): full-phrase neural audio and measured word timings; embedded into the Rust preparation command.
- [scripts/prepare_azure_speech.py](scripts/prepare_azure_speech.py): hidden local credential prompt, Azure Sofie recordings and measured word boundaries; embedded into the Rust Azure preparation command.
- [scripts/build_release.py](scripts/build_release.py): Ubuntu 26.04 `.deb` and checksums from an explicit file allowlist, without credentials.
- [scripts/build_windows.sh](scripts/build_windows.sh) & [packaging/learn-swedish.iss](packaging/learn-swedish.iss): Windows bundle and its per-user Inno Setup installer.

On Ubuntu 26.04 x86_64, build the `.deb` with `python3 -B scripts/build_release.py`
(after the Windows installer, so that `SHA256SUMS` covers both).
Artifacts are written to the ignored `dist` directory. The keyboard voices come
from the published v0.2.0 archive in `dist`; recordings in the user's data directory
are never read by the release packager.

```sh
# Core behavior, without requiring GTK development libraries or a display:
cargo test --locked --no-default-features

# Speech preparation regression test (using the speech-setup environment):
"${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish/piper-env/bin/python" \
  -B -m unittest discover -s scripts -p 'test_prepare_speech.py'

# Live story speech worker tests:
python3 -B -m unittest discover -s scripts -p 'test_live_azure_speech.py'

# Azure preparation tests: mocked synthesis, no key or cloud calls:
"${XDG_DATA_HOME:-$HOME/.local/share}/learn-swedish/azure-env/bin/python" \
  -B -m unittest discover -s scripts -p 'test_prepare_azure_speech.py'

# Full build and default tests:
cargo build --locked
cargo test --locked

# Native widget flow, using a virtual display:
sudo apt install xvfb
GSK_RENDERER=cairo xvfb-run -a -s '-screen 0 1366x768x24' \
  cargo test --locked --bin learn-swedish -- --ignored

# Optional: also play two real prepared phrases through your audio device:
LEARN_SWEDISH_TEST_REAL_AUDIO=1 GSK_RENDERER=cairo \
  xvfb-run -a cargo test --locked --bin learn-swedish -- --ignored

# If these Cargo subcommands are not installed with your Ubuntu Rust packages:
sudo apt install rustfmt rust-clippy
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
```

The virtual-display test plays silent WAV fixtures through GStreamer's
clock-synchronized fake audio sink (no model or audio device needed). It checks
typed-character/feedback ordering, word-by-word highlights, bilingual text,
correct/incorrect phrase selection, independent speech toggles, unavailable
audio, immediate cancellation, manual progression, switching sets, committed
punctuation, completion and restart. Real Swedish-layout dead-key
composition, audible pronunciation, and the final GNOME desktop experience
also need checking interactively on the target machine.
