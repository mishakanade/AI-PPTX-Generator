// Developer tool: records docs/images/demo.gif, the short animation at the top of the README.
//
// It drives the app with a pretend AI (tools/ui_demo.py), so no API key is needed. Start the
// demo first, then run this from the project folder (needs Node.js with Playwright, and
// Python with Pillow to assemble the GIF):
//     python -m streamlit run tools/ui_demo.py --server.port 8503 &
//     node tools/record_demo.js
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

const URL = 'http://localhost:8503';
const frames = [];          // [file, how long it is shown in ms]

(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'demo-'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, locale: 'en-US' });
  const shot = async (ms) => {
    const file = path.join(dir, `${String(frames.length).padStart(3, '0')}.png`);
    await page.screenshot({ path: file });
    frames.push([file, ms]);
  };
  const main = page.locator('[data-testid="stMain"]');

  await page.goto(URL, { waitUntil: 'networkidle' });
  await page.waitForTimeout(5000);
  await shot(1800);
  const topic = page.getByPlaceholder('The History of Space Exploration');
  for (const word of ['The future', ' of urban', ' mobility']) {      // typing, in three steps
    await topic.pressSequentially(word, { delay: 20 });
    await shot(350);
  }
  await page.keyboard.press('Tab');
  await page.waitForTimeout(600);
  await page.getByRole('button', { name: /Generate/ }).click();
  await page.waitForTimeout(700);
  await shot(1200);                                                  // the progress
  await page.waitForTimeout(9000);
  await main.evaluate(el => el.scrollTo(0, 0));
  await page.waitForTimeout(800);
  await shot(3000);                                                  // the result
  await page.getByRole('tab', { name: /Quality/ }).click();
  await page.waitForTimeout(1200);
  await shot(2000);
  await page.getByRole('tab', { name: /Design/ }).click();
  await page.waitForTimeout(1200);
  await shot(1500);
  await page.locator('.st-key-style_bold button').click();          // the Bold style
  await page.waitForTimeout(2500);
  await shot(1800);
  await page.getByRole('tab', { name: /Slides/ }).click();
  await page.waitForTimeout(1200);
  await main.evaluate(el => el.scrollTo(0, 0));
  await page.waitForTimeout(600);
  await shot(3500);
  await browser.close();

  const list = path.join(dir, 'frames.json');
  fs.writeFileSync(list, JSON.stringify(frames));
  const out = path.join(__dirname, '..', 'docs', 'images', 'demo.gif');
  execFileSync('python3', ['-c', `
import json, sys
from PIL import Image
frames = json.load(open(sys.argv[1]))
images = [Image.open(f).convert("RGB").resize((960, 600), Image.LANCZOS) for f, _ in frames]
palette = images[0].quantize(colors=128, method=Image.Quantize.MEDIANCUT)
images = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in images]
images[0].save(sys.argv[2], save_all=True, append_images=images[1:],
               duration=[ms for _, ms in frames], loop=0, optimize=True)
`, list, out], { stdio: 'inherit' });
  console.log(`wrote ${out} (${Math.round(fs.statSync(out).size / 1024)} KB, ${frames.length} frames)`);
})();
