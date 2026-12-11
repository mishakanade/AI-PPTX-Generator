# Changelog

What changed in each version, in plain words. Newest first.

## Unreleased

- Icons on cards and key figures, chosen by the AI from 144 line icons (Lucide, ISC license)
  and drawn in the theme's colours; left out where the text would not fit with them.
- Undo for the last ten changes to the content.
- The result's tabs remember the open one: choosing a style no longer jumps back to "Slides".
- An animated demo at the top of the README.
- Pictures without a description (icons, the logo) no longer carry the file name "image.png"
  as their description for screen readers.

## 0.2.0 - 2026-12-11

The first release. Everything below is new compared with the original prototype, which
made simple bullet-point slides with Gemini.

### Presentations
- 13 slide types (bullets, photo, two columns, cards, key numbers, chart, quote, key
  statement, timeline, table, agenda, section, closing), each with layout variants.
- 5 design styles × 32 colour themes, or your own colours, checked for contrast.
- Native, editable PowerPoint charts; charts from your own CSV or Excel data, with the
  numbers taken from the table, never from the AI.
- Your logo in a free corner of every slide; slide transitions; speaker notes.
- Real slide titles, alternative text and decorative marks for screen readers.

### Writing the content
- Gemini, ChatGPT (OpenAI) or Claude (Anthropic) through their APIs, or any AI chat by
  copy & paste, without a key.
- The purpose of the talk, its audience and its length shape the storyline; titles state
  takeaways; an automatic quality check and an editor's pass improve the draft.
- Plan first: see and edit the list of slides before they are written.
- Long documents are read whole, part by part.
- Failures are explained in plain words, with what to do.

### Working with the result
- Change the design at any time without asking the AI again; edit text, delete slides,
  rewrite one slide, swap or upload photos.
- Save a project and open it later; download as PPTX or PDF.
- Interface in English and Russian; works on a phone.
- A new layout of the page: the result first, in tabs (slides, design, quality, edit,
  photos, notes); a shorter form.

### For developers
- About 1,300 automated tests, including checks against LibreOffice's real rendering,
  WCAG text contrast in every theme, and random damage to model answers and project files.
- ruff lint, GitHub Actions, a Dockerfile, Streamlit Cloud setup, `tools/ui_demo.py` (the
  app with a pretend AI) and `tools/evaluate.py` (the app against a plain chat request).
