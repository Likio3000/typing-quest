# LevelsSource

Source materials for generating `TypingGame/levels.json`.

## Structure

- `spec.json`: Generation recipe (seed, static levels, drills, wordlists, templates).
- `wordlists/`: One word per line lists used for word-based levels.
- `templates/`: Text templates with `{{PLACEHOLDER}}` tokens for data-entry and story levels.
- `data/`: Text lists used by templates (names, cities, products, etc.).

## Generate Levels

```sh
python3 scripts/generate_levels.py --validate
```

Run this from the repository root, or use `make levels`. With `--validate`, the
generator checks the full catalog against `target_count` in `spec.json` before
writing. If a source is empty and ten levels disappear, the command fails and
leaves the previous catalog intact. Update the count when intentionally changing
the catalog size.

For a preview, use `--count 5 --output preview.json` with `--validate`. The count
check runs before the preview is trimmed. Run the synthetic tests with
`python3 -m unittest discover -s tests -v`.

## Template Placeholders

Supported placeholders include:

- `{{FIRST_NAME}}`, `{{LAST_NAME}}`, `{{NAME}}`
- `{{CITY}}`, `{{STATE}}`, `{{STREET}}`, `{{ZIP}}`
- `{{COMPANY}}`, `{{DEPARTMENT}}`, `{{PRODUCT}}`
- `{{DATE}}`, `{{TIME}}`
- `{{AMOUNT}}`, `{{PERCENT}}`, `{{QTY}}`
- `{{INVOICE}}`, `{{ORDER}}`, `{{TICKET}}`, `{{ID}}`
- `{{SKU}}`, `{{MODEL}}`, `{{SERIAL}}`
- `{{PHONE}}`, `{{EMAIL}}`
- `{{CODE}}`, `{{GATE}}`
- `{{NOTE}}`, `{{OBJECT}}`, `{{ACTION}}`, `{{ADJECTIVE}}`

If you add a new placeholder, update `scripts/generate_levels.py`.
