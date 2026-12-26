# LevelsSource

Source materials for generating `TypingGame/levels.json`.

## Structure

- `spec.json`: Generation recipe (seed, static levels, drills, wordlists, templates).
- `wordlists/`: One word per line lists used for word-based levels.
- `templates/`: Text templates with `{{PLACEHOLDER}}` tokens for data-entry and story levels.
- `data/`: Text lists used by templates (names, cities, products, etc.).

## Length fields

Use a positive integer for `length` and two whole numbers for `wordLengthRange`.
For example, `[1, 6]` works. Python can compare `true` as if it were `1`, but
Swift rejects `[true, 6]` when decoding the catalog. A single invalid level
can send the app to its fallback exercise. Keep booleans for flags such as
`includeSpaces`. Run `make levels` to validate before replacing the catalog.

## Generate Levels

```sh
python3 scripts/generate_levels.py --validate
```

This regenerates `TypingGame/levels.json` and validates the output.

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
