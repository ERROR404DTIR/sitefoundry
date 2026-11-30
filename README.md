# sitefoundry

SiteFoundry turns a folder of Markdown notes into a browsable static website. It is designed for small documentation sites, project notes and personal knowledge pages where a full Node-based build chain would be unnecessary.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/flow.svg" alt="sitefoundry animated workflow" width="100%">

## Features

- Build nested pages from Markdown files without a JavaScript toolchain.
- Render headings, paragraphs, lists, inline code and fenced code blocks.
- Escape HTML by default and reject unsafe link schemes.
- Generate a responsive index page and a small local stylesheet.

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies

## Quick start

```bash
python3 main.py content --output public --title "Project Docs"
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Project layout

- `main.py` — command-line interface and core logic
- `tests/test_main.py` — regression tests for validation and core behavior
- `assets/flow.svg` — animated project workflow illustration

## Design notes

The tool is intentionally local-first. It does not require an account, send telemetry or store credentials. Network-facing tools make only the requests needed for the requested operation.

## Contributing

Please include a regression test for each behavior change. Keep the standard-library runtime dependency-free and document any change to command syntax or report fields.

## License

MIT. See [LICENSE](LICENSE).
