# 🔍 Python JSON Explorer

Explore, query, and transform JSON files from the command line.

**Zero dependencies — pure Python stdlib.**

## Usage

```bash
# Pretty print
python json_explorer.py data.json

# Extract nested value
python json_explorer.py data.json --path users.0.name

# List all keys
python json_explorer.py data.json --keys

# Flatten nested JSON
python json_explorer.py data.json --flatten

# Statistics
python json_explorer.py data.json --stats

# Pipe from stdin
curl -s https://api.github.com/users/octocat | python json_explorer.py - --keys
```

## Features

- Pretty print with syntax highlighting
- Dot-notation path queries (`users.0.name`)
- List all keys recursively
- Flatten nested structures
- JSON statistics (depth, types, key count)
- Stdin support for piping

## Related

- [python-csv-toolkit](https://github.com/spinov001-art/python-csv-toolkit) — CSV processing
- [python-api-tester](https://github.com/spinov001-art/python-api-tester) — REST API testing
- [awesome-python-automation-2026](https://github.com/spinov001-art/awesome-python-automation-2026) — Automation tools

## License

MIT
