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

This regenerates `TypingGame/levels.json` and validates the output.

## Template Placeholders

Use the exact uppercase names below. For example, `{{AMOUNT}}` generates a
price. A typo such as `{{amount}}` or `{{AMOUNT2}}` can leave a field in the
finished text. With `--validate`, the generator reports the affected level,
template and unresolved identifier before writing the catalog. Static levels
can still use literal double braces.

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
