# Campaign workflow

This is a visual-storytelling workflow, not a batch of isolated phone mockups.

## Input triage

Classify every supplied image before using it:

- **Real app UI:** authoritative product evidence. Preserve it.
- **Existing marketing screenshot:** extract only the actual in-app content; discard the old headline, background, frame, badge, and decoration.
- **Brand icon:** a color and character reference, not an oversized decorative badge.
- **No UI available:** only campaign-only concept/hook artwork is honest. Label it as concept art and request real captures for a publishable listing.

## Plan the sequence

Use the product truth to assign a one-sentence promise and source UI to each frame. Typical roles:

| Role | Purpose | UI rule |
| --- | --- | --- |
| Hook | The strongest credible outcome | Optional no-UI campaign artwork |
| Proof | Demonstrate the core interaction | A large, readable real UI crop |
| Differentiator | Show a distinctive use case or feature | Different real capture and silhouette |
| Confidence | Personalization, sharing, privacy, or another credible reason to trust it | Real supporting UI or restrained graphic support |
| Close | A concise, honest invitation or result | UI evidence or no-UI campaign art |

Do not use every role mechanically. For a small product, three truthful frames are stronger than six padded ones.

## OpenAI image prompt rules

For each AI-generated frame, state: the exact canvas size, frame role, confirmed benefit, source screenshot role, app icon role, visual direction, and one short approved headline. Require that source UI remain faithful. Ask for one complete frame, not a collage or strip.

Strong prompt constraints:

- A source screenshot is product evidence, not a layout to copy.
- Preserve visible labels, metrics, controls, and product meaning.
- Use one clear composition and one focal point.
- Give adjacent frames different device crops, headline placement, silhouette, and background treatment.
- Make vital text and product UI readable at thumbnail size.
- Omit decorative badges, ratings, awards, fake logos, made-up claims, and generic filler.
- If a breakout cannot faithfully use a complete visible source element, omit it.

## QA gate

Reject and regenerate or retouch frames with fabricated UI, garbled UI text, a misleading device platform, an unsupported marketing claim, a repeated template composition, clipped type, a headline too small to read in a listing, or indistinct visual hierarchy.
