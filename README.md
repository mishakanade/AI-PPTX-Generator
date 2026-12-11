# AI-PPTX-Generator

An open-source app that turns a topic or a document into an editable PowerPoint presentation.
An AI of your choice writes the content (Gemini, ChatGPT or Claude through their APIs, or any
AI chat by copy & paste), Unsplash supplies the photos, and a layout engine designs every
slide in the style and colours you choose.

It is a BYOK (Bring Your Own Key) application: you use your own API keys.
The project is in alpha and is built solo, so expect changes.

![A topic typed, the presentation written, checked and redesigned in a few clicks](docs/images/demo.gif)

![Example slides in five styles and six colour themes](docs/images/slides.jpg)

*Slides of the built-in example deck in several styles and colour themes, as the app draws them.*

![The app: the form on the left; a finished presentation with its downloads and tabs on the right](docs/images/interface.png)

## What it does

- **Your choice of AI.** Gemini, OpenAI (ChatGPT models) or Anthropic (Claude) through their
  APIs, with the model name editable. Or **no API key at all**: in copy & paste mode the app
  gives you a request to paste into ChatGPT, Claude, Gemini or any other AI chat, and builds
  the presentation (photos included) from the answer you paste back.
- **Content from a topic or a document.** Type a topic, or attach a TXT, PDF or DOCX file.
  A long document is read whole: part by part, each part digested, and the slides written from
  the digest of all of it (up to about 300,000 characters) instead of from the first pages. Choose the tone, the amount of text per slide
  and the number of slides, and add your own wishes.
- **Built for a purpose, not just a topic.** Choose what the talk is for (inform, persuade,
  teach, report, pitch), who listens and how long it lasts: the slides follow a storyline
  made for that purpose, titles state takeaways instead of naming topics, and speaker notes
  are as long as the talk needs.
- **Checked and improved, automatically.** After writing, the app checks every slide
  (topic-label titles, filler phrases, repeated points, too much text, numbers without
  numbers, a slide in another language…), shows a quality score, and lets the AI fix what it
  found in a second pass. The revision is kept only if it is not worse by the same checks.
- **Plan first, if you like.** Tick "Show me the plan first": the AI proposes the list of slides
  (type, title, one-line focus), you edit it, and only then the slides are written by it.
- **13 slide types.** The model picks the type that suits each slide: bullets, full-screen photo,
  two columns, cards, key numbers, chart, quote, key statement, timeline, table, agenda,
  section divider and closing takeaways.
- **Your data, exact charts.** Upload a CSV or Excel table: the app prepares charts from it
  and the AI only chooses which ones to show and what they mean. The numbers in the charts come
  from your table, never from the model.
- **Icons.** Cards and key figures get line icons chosen by the AI from a set of 144
  (Lucide), drawn in the colours of the theme.
- **Native, editable charts.** Column, bar, line and doughnut charts are real PowerPoint charts,
  so the data can be edited after download.
- **5 design styles × 32 colour themes, or your own colours.** Minimal, Editorial, Corporate,
  Soft and Bold, each working with every palette. Custom colours (for example your brand's)
  are checked for contrast and adjusted where text would be hard to read. Slides of the same type alternate between layout variants
  (photo on the left or right, card grid or numbered list, and so on).
- **Text that fits.** The engine measures text before placing it, so titles and paragraphs
  shrink or grow to fit their space instead of overlapping.
- **Your logo on every slide.** It is placed automatically in a free corner of each slide,
  never over text, photos or charts; transparent PNGs keep their transparency.
- **Slide transitions.** Fade, push or wipe between slides, played by PowerPoint.
- **Accessible files.** Every slide has a real PowerPoint title (shown in the outline view and
  the slide list, announced by screen readers), photos carry alternative text, and decorative
  shapes are marked as such, so PowerPoint's accessibility check has nothing to report.
  Every text meets the WCAG contrast rules against what is really behind it, in all
  32 themes, even over a white or a black photo.
- **Speaker notes.** Optionally, the model writes what to say on each slide; the notes go into
  PowerPoint's presenter view. Photo credits are added to the notes as well.
- **Instant redesign.** After generation, pick another style or theme: the file is redrawn
  with the same content, without a new request to the AI.
- **Undo.** Every change to the content (an edit, the AI's fixes, a slide rewritten, a photo
  swapped) can be taken back, up to the last ten.
- **Edit before you download.** Change titles and text or delete slides in a simple form;
  the file is redrawn without asking the model again. Or let the AI rewrite a single slide,
  optionally with a wish such as "shorter" or "turn it into a chart".
- **Your photos, your choice.** Swap any slide's photo for another one from Unsplash, upload
  your own picture, or remove it.
- **Save and reopen projects.** One `.project.json` file keeps the text, photos, style and
  colours, so you can come back later, restyle and download again without asking the AI.
- **PDF too**, where LibreOffice is installed: a "Make a PDF" button appears next to the download.
- **Preview in the browser** before you download.
- **Interface in English or Russian**, chosen from the browser's language and switchable in
  the sidebar. The presentation itself is written in the language of your topic.

## Getting started

1. Get the API keys you need:
   - one AI key: Gemini (https://aistudio.google.com/api-keys), OpenAI
     (https://platform.openai.com/api-keys) or Anthropic (https://platform.claude.com),
     or none if you will use the copy & paste mode with an AI chat
   - Unsplash (optional, for photos): https://unsplash.com/developers
2. Clone the project and open its folder:
   ```bash
   git clone https://github.com/mishakanade/AI-PPTX-Generator.git
   cd AI-PPTX-Generator
   ```
3. Install the libraries (Python 3.11 or newer):
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to a new file named `.env` and put your keys into it
   (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `UNSPLASH_CLIENT_ID`). Without the
   Unsplash key the app still works, just without photos.
5. Start the app:
   ```bash
   python -m streamlit run app.py
   ```

Instead of step 4 you can paste the keys into **API keys** in the app's sidebar. Keys typed
there are kept only for that browser session and are never saved.

### With Docker

If you have Docker, steps 3 to 5 are two commands, and the PDF export works out of the box
(the image includes LibreOffice and the fonts it needs):

```bash
docker build -t ai-pptx-generator .
docker run -p 8501:8501 --env-file .env ai-pptx-generator
```

Then open http://localhost:8501. Without a `.env` file, leave out `--env-file .env` and type
the keys into the sidebar.

## Publishing the app

The simplest place is Streamlit Community Cloud: free, and it works from a phone too.

1. Open https://share.streamlit.io and sign in with GitHub.
2. **Create app** → **Deploy a public app from GitHub**.
3. Repository: this one; branch: the one you want to try; main file path: `app.py`.
4. Optionally pick an address under **App URL**, then **Deploy**. The first start takes
   several minutes: `packages.txt` makes it install LibreOffice too, for the PDF export.
5. When the page opens, choose the AI in the sidebar and paste your keys there.

Every push to that branch updates the app by itself.

On such a hosting there is no `.env` file. Either let every visitor paste their own key in
the sidebar (true BYOK), or give the app your keys under **Settings → Secrets**, in TOML format:

```toml
GEMINI_API_KEY = "..."
UNSPLASH_CLIENT_ID = "..."
```

Keys set as secrets are used by **everyone** who opens the app, and a public app can be
opened by anyone with its address. For your own use, either paste the keys in the sidebar
each time (they are kept only for that browser session), or make the app private under
**Settings → Sharing** before adding secrets.

If the first start fails while installing LibreOffice, delete `packages.txt`: the app then
runs without the PDF button.

## How it works

```
topic / document
      │
      ▼
content/prompt.py   builds the request: slide types, text limits, tone, language
      │
      ▼
content/llm.py      asks the chosen AI for JSON in a strict schema, retries and falls back on failures
                    (or: the user pastes the answer of an AI chat)
      │
      ▼
content/schema.py   checks the answer and repairs it, so every slide can be drawn
      │
      ▼
images/unsplash.py  finds one distinct photo per slide, in parallel
      │
      ▼
render/layouts.py   one layout per slide type; asks the style how cards, titles and covers look
      │
      ├──▶ render/pptx_backend.py   draws the slides into the .pptx file
      └──▶ render/html_backend.py   draws the same slides as HTML for the preview
```

Layouts do not draw directly. They describe each slide as a list of simple shapes
(boxes, text blocks, pictures, charts) measured in inches, and two painters draw that same
description: one into PowerPoint, one into the browser. That is why the preview matches the file.

## Project structure

```
app.py                       the Streamlit page: puts the parts below together, top to bottom
interface/
  common.py                  translations, small helpers, values shared by the parts
  sidebar.py                 language, AI provider and keys, the content form, opening a project
  design.py                  colour theme, custom colours, transition, logo, style cards
  generation.py              writing the content: API, copy & paste with a chat, plan first
  result.py                  drawing the file, preview, download, editing, photos, notes
  history.py                 undo: earlier versions of the content
ui_text.py                   every text of the interface, in English and Russian
generator/
  config.py                  API keys and model names
  content/
    presets.py               tone and text-amount presets
    prompt.py                builds the request for the AI (API or chat)
    llm.py                   sends it, retries, falls back to plain JSON if the schema is rejected
    providers/               one module per AI provider: Gemini, OpenAI, Claude
    schema.py                slide types and fields; validation and repair of the answer
    documents.py             reads TXT / PDF / DOCX
    editing.py               slides as editable text and back
    storytelling.py          purposes, storylines and writing rules the prompts apply
    quality.py               the automatic content checks and the quality score
    data.py                  the user's tables: reading, the chart menu, filling charts with real numbers
  design/
    themes.py                the 32 colour palettes
    colors.py                derives card, line, text-on-accent and chart colours from a palette
    styles.py                the 5 design styles
    sample_deck.py           built-in example presentation (style previews, tests)
  images/
    unsplash.py              photo search, download and credits; the user's own pictures
  project.py                 saving a project to one JSON file and opening it again
  export.py                  converting the .pptx to PDF with LibreOffice, if installed
  render/
    primitives.py            the shapes a slide is described with
    textfit.py               text measurement: line wrapping, shrink-to-fit
    font_metrics.json        character widths of Calibri, Arial and Georgia
    layout_tools.py          shared helpers for layouts and styles
    layouts.py               one layout function per slide type, with variants
    builder.py               entry point: content + style + theme + photos → slides
    pptx_backend.py          draws slides into a .pptx file
    html_backend.py          draws slides as HTML for the preview
    logo.py                  puts the logo into a free corner of each slide
    icons.py, icons/         the line icons (Lucide, ISC license) and their colouring
tests/                       automated tests (see below); render_check.py reads a drawn PDF back
tools/
  render_samples.py          saves the example deck in every style to samples/
  build_font_metrics.py      regenerates font_metrics.json
  readme_images.py           makes docs/images/slides.jpg, the example slides above
  build_icons.py             turns Lucide's SVG icons into the masks in render/icons/
  record_demo.js             records docs/images/demo.gif from ui_demo.py (Node.js, Playwright)
  evaluate.py                compares the app with a plain "make a presentation" request
  ui_demo.py                 the app with a pretend AI, to look at every screen without keys
.streamlit/config.toml       look of the interface
packages.txt                 system programs Streamlit Cloud installs (LibreOffice, fonts)
Dockerfile                   the app in a container, LibreOffice included
pyproject.toml               settings of the development tools (pytest, ruff)
```

How to help: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Development

Install the extra tools and run the tests (about 5 seconds, no API keys needed):

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

Before a commit, let `ruff` look over the code for likely mistakes (unused or undefined
names, imports out of order, and so on; the rules are in `pyproject.toml`).
`--fix` repairs what can be repaired safely:

```bash
ruff check . --fix
```

The tests check, among other things, that on every slide type, in every style, text and
photos stay on the slide, every text fits its box and no texts overlap. They also run on
GitHub for every push.

`tests/test_fuzz.py` damages valid presentations at random, hundreds of times (wrong types,
missing fields, cut-off answers, prose around the JSON), and checks that every answer is either
repaired and drawn or refused with a clear message, never a crash.

Those checks trust the engine's own text measurements. `tests/test_rendering.py` checks
them against a real renderer: LibreOffice draws every style, and the PDF is read back to
see where each line actually landed (outside its box, overlapping, or missing). It runs
where LibreOffice, `pymupdf` and the free twins of the Office fonts are installed
(on Ubuntu: `libreoffice-impress fonts-crosextra-carlito fonts-liberation`), and on GitHub
in a job of its own; elsewhere it is skipped. The same test measures the contrast of every
line of text against the real pixels behind it (the slide drawn once more without text), with
the hardest photos: plain white and plain black.

To click through the whole interface without API keys (a pretend AI answers with the
example presentation, nothing is sent anywhere):

```bash
python -m streamlit run tools/ui_demo.py
```

To look at the designs without API keys, save the example deck in every style:

```bash
python tools/render_samples.py --theme "Dark Modern"
```

Add `--stress` for a deck of deliberately long texts, and `--pdf` to also get PDF files
(needs LibreOffice).

### Is it better than just asking a chat?

`tools/evaluate.py` answers that with numbers. For each of a set of topics (built in, or your
own file) the same model writes two presentations: one from a plain "make a presentation about
X" request, one the app's way. Both are measured by the app's automatic check, and then a
judge model scores them on message, storyline, specifics, fit for the audience and slide
design, without knowing which is which, twice, with the order swapped. It needs an API key
and makes about seven requests per topic:

```bash
python tools/evaluate.py --provider gemini --judge-provider claude --limit 3
```

The report is written to `evaluation/report.md`, with both presentations of every topic next
to it (`--pptx` also draws them).

### Adding a design style

Subclass `Style` in `generator/design/styles.py`, override what should look different
(fonts, `frame`, `card`, `cover`, decorations) and add it to `STYLES`. It appears in the
app automatically, and the tests check it like the others.

## License

MIT: you may use, change and share this code freely, also commercially, as long as the
copyright notice stays with it. See [LICENSE](LICENSE). What changed in each version is
in [CHANGELOG.md](CHANGELOG.md).
