# Simple CSP Validator

A command-line tool to quickly check a Content Security Policy (CSP) string for common security weaknesses, such as ensuring `unsafe-inline` or wildcards are not used in critical directives.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **XSS Detection**: Flags `'unsafe-inline'` and `'unsafe-eval'`.
*   **Wildcard Check**: Warns about `*` in `default-src` or `script-src`.
*   **Direct Input**: Accepts the CSP string directly as an argument.

## Usage

```bash
python run_validator.py "value"
```

### Examples

**1. Check Safe CSP**
```bash
python run_validator.py "default-src 'self'; script-src 'self' https://trusted.cdn.com"
# Output: CSP looks reasonably secure
```

**2. Check Unsafe CSP**
```bash
python run_validator.py "default-src *; script-src 'unsafe-inline'"
# Output: Found 2 potential security risks...
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
