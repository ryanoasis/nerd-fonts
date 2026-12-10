### Contents

These are the source glyphs for the 'Seti and Original' icon set.

Files for the 'Original' set have a `_nf` suffix to avoid any mixup with the Seti filenames.

`generate-original-source.py` generates a font file from all these individual glyphs. That font is then used for the actual patching process. This will be done automatically for PRs by the CI.

The codepoints and names of the icons here have to be put into `icons.tsv`.

If you push a new svg-file here it will be run through Inkscape 'simplify-path'! Keep that in mind.

The simplification is also automated for every push via `optimize-original-source.sh`.

### AI brand icons

The ten AI brand SVGs at offsets 194–203 in `icons.tsv` come from Lobe Icons 1.107.0. Each `<name>_nf.svg` uses the monochrome `<name>.svg` from that release: `anthropic`, `cursor`, `deepseek`, `huggingface`, `meta`, `copilot` (Microsoft Copilot), `nvidia`, `opencode`, `qwen` and `geminicli` (Gemini CLI). [Upstream SVGs](https://github.com/lobehub/lobe-icons/tree/979a584b5e04a0354532c3ec296092ce57d9a9c9/packages/static-svg/icons) · [MIT license](../glyphs/original-source/LICENSE-LobeHub.txt)
