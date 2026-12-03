# App Store & Google Play Screenshot Skill — WowShots

[![skills.sh installs](https://skills.sh/b/mark-maher-moris/app-store-screenshots-skill-wowshots)](https://skills.sh/mark-maher-moris/app-store-screenshots-skill-wowshots)

WowShots is an open-source AI agent skill for creating App Store and Google Play screenshot campaigns from real iOS, Android, iPad, and Mac app UI. It helps developers plan a benefit-led screenshot story, write ASO-aware headlines, and export store-ready PNGs with a local Python renderer and editable JSON brief.

Made for mobile developers and founders who need a stronger launch page without losing control of the product story or the source files.

## See the difference

These before-and-after examples show the kind of campaign thinking the skill encourages: a stronger opening message, varied compositions, and real product screens used as proof. The illustrated “after” designs are visual references for an art-directed workflow; the included local renderer produces simpler UI-first layouts.

### Amy Food Journal

![Before and after App Store screenshot campaign for Amy Food Journal](assets/showcase/amy-food-journal-before-after.png)

### RevenueCat

![Before and after App Store screenshot campaign for RevenueCat](assets/showcase/revenuecat-before-after.png)

## What you get

- A campaign plan that gives each screenshot a specific job
- Short headlines based on supported product benefits
- An editable `brief.json` and numbered PNG exports
- Local rendering with Python and Pillow; no account or API key required
- Starting canvas presets for iPhone, Android, iPad, and Mac
- An iPhone asset validator and a visual review checklist

The skill works best with **real screenshots of your app**. It keeps the UI as the source of truth and builds the message around it. If you have no product captures yet, ask for a clearly labeled concept set rather than presenting invented UI as a shipped feature.

## Install the AI agent skill

Install with the [skills CLI](https://www.skills.sh/docs/cli):

```bash
npx skills add mark-maher-moris/app-store-screenshots-skill-wowshots
```

The CLI lets you choose a supported coding agent and install scope. For manual Codex installation, use the instructions below.

### Codex

Clone this repository into your personal skills directory, then refresh your skills or restart Codex:

```bash
git clone https://github.com/mark-maher-moris/app-store-screenshots-skill-wowshots.git ~/.codex/skills/app-store-screenshots
```

In your app project, ask Codex:

```text
Create a 5-image App Store screenshot campaign for my iPhone app.
Use the real captures in ./screens and focus on these benefits: [your benefits].
```

### Other coding agents

The skills CLI supports multiple coding agents. If installing manually, place `SKILL.md` together with `scripts/`, `references/`, and `templates/` in a skills location your agent can read. Point the agent to `SKILL.md` and provide your store link or app project, target devices, current UI captures, and the benefits you want customers to understand.

## Render locally

You can use the renderer directly without an agent:

```bash
python3 -m pip install -r requirements.txt
cp templates/brief.example.json brief.json
mkdir -p screens
```

Add your own images at `screens/home.png` and `screens/focus.png`, or change the `screen` paths in `brief.json`. Edit the app name, copy, colors, and preset, then run:

```bash
python3 scripts/render_screenshots.py brief.json
```

The renderer writes ordered files such as `output/01-plan-your-day.png`. Image paths and `output_dir` are resolved relative to the brief file. Every slide in the local renderer requires a source screen. Its layouts are intentionally simple; the example brief’s `campaign` fields document intent, while the renderer uses the slide, brand, and preset fields to draw the images.

For iPhone output, run:

```bash
python3 scripts/validate_ios_assets.py output/
```

The validator checks basic image properties and supported iPhone portrait sizes. Review every export at full size and thumbnail size for legibility, cropping, accuracy, and consistency. Confirm the current device and locale requirements in [App Store Connect](https://appstoreconnect.apple.com/) or [Google Play Console](https://play.google.com/console/) before uploading.

## How the skill works

1. **Learn the product.** Read the app link or project and use supplied UI captures to understand what actually ships.
2. **Plan the set.** Give each frame one benefit and one piece of product proof. Lead with the strongest customer outcome.
3. **Write the copy.** Use clear category language naturally, and keep every claim supported by the product.
4. **Create the images.** Use the local compositor for repeatable UI-first exports. For a more expressive campaign, an agent can art-direct additional assets with an optional image generation workflow and make final corrections with deterministic tools.
5. **Check the result.** Inspect the images, validate dimensions, revise weak frames, and export a separate set for each requested locale.

The optional image-generation path depends on the coding agent's available tools. Prefer its built-in image-generation tool; otherwise use a direct API integration only if you have already configured it outside chat, such as in an environment variable or secret manager. Never paste API keys into chat or save them in the brief or repository. Use real UI captures as references, preserve the source screens, and check final text and dimensions. The local renderer does not call an external service.

## Project files

| Path | Purpose |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Agent workflow and quality rules |
| [`templates/brief.example.json`](templates/brief.example.json) | Starting point for an editable campaign brief |
| [`scripts/render_screenshots.py`](scripts/render_screenshots.py) | Local PNG renderer |
| [`scripts/validate_ios_assets.py`](scripts/validate_ios_assets.py) | Basic iPhone export checks |
| [`references/`](references/) | Campaign, copy, and store specification guidance |
| [`assets/showcase/`](assets/showcase/) | Before-and-after examples |

## Contributing

Improvements to layouts, presets, validation, and documentation are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Use only images and product details you have the right to share.

## License

[MIT](LICENSE) © 2026 Mark Maher Moris.

## Optional visual workflow

This skill is free and independent. If you want a browser-based screenshot design workflow, [WowShots](https://wowshots.app/?utm_source=github&utm_medium=referral&utm_campaign=app_store_screenshots_skill&utm_content=readme_cta) is an optional companion.
