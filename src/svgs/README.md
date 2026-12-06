### Contents

These are the source glyphs for the 'Seti and Original' icon set.

Files for the 'Original' set have a `_nf` suffix to avoid any mixup with the Seti filenames.

`generate-original-source.py` generates a font file from all these individual glyphs. That font is then used for the actual patching process. This will be done automatically for PRs by the CI.

The codepoints and names of the icons here have to be put into `icons.tsv`.

If you push a new svg-file here it will be run through Inkscape 'simplify-path'! Keep that in mind.

The simplification is also automated for every push via `optimize-original-source.sh`.

### AI service and coding agent icons

The AI service and coding agent SVGs at offsets 194–222 and 224–229 in `icons.tsv`, except Aider, come from Lobe Icons 1.107.0. Each `<name>_nf.svg` uses the monochrome `<name>.svg` from that release. [Upstream SVGs](https://github.com/lobehub/lobe-icons/tree/979a584b5e04a0354532c3ec296092ce57d9a9c9/packages/static-svg/icons) · [MIT license](../glyphs/original-source/LICENSE-LobeHub.txt) · [Visual reference catalog](https://ailogocollection.com/)

`aider_nf.svg` uses the foreground letter from Aider's pinned-tab mask with the square background removed. [Upstream mask](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/website/assets/icons/safari-pinned-tab.svg) · [Apache 2.0 license](../glyphs/original-source/LICENSE-Aider.txt)

`commandcode_nf.svg` uses Command Code's black logomark. The Command symbol is cut out of the rounded square so both shapes render in a single font color. [Brand guide](https://commandcode.ai/brand) · [Upstream favicon](https://github.com/CommandCodeAI/commandcode-status/blob/f7f7b9faeb141c028dd41ff3063310bbfcead0b9/assets/favicon.svg) · [MIT license](../glyphs/original-source/LICENSE-CommandCode.txt)

`typesafe_nf.svg` uses the TypeSafe provider emblem from models.dev. Its path matches the emblem on TypeSafe’s website. [Provider SVG](https://github.com/anomalyco/models.dev/blob/ab2f233e11d0df692529ff9c67e64f61c89ae79a/providers/typesafe/logo.svg) · [TypeSafe](https://typesafe.ai/) · [MIT license](../glyphs/original-source/LICENSE-models.dev.txt)
