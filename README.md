# Api Contract Validator

Offline JSON API contract checker with explicit schema subset, nested validation and CI-friendly diagnostics.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![License MIT](https://img.shields.io/badge/License-MIT-green)

## Quick start

Python 3.10+; standard library only. Clone or extract the repository, then run from its root.

```bash
python3 contract.py examples/schema.json examples/response.json
```

Use the example contract as a starting point. Supported keywords: type, properties, required, additionalProperties (boolean), items, enum, minLength, maxLength, minimum, maximum. Every schema node needs an explicit type.

## Scope and limitations

Intentionally limited JSON Schema-inspired subset, not standards-compliant JSON Schema or OpenAPI validation. Unsupported keywords cause errors instead of silent acceptance. Does not send HTTP requests. Diagnostics omit values but property names may be sensitive. Exit 1 for invalid data, 2 for invalid arguments/schema.



## Development

```bash
python3 -m unittest discover -s tests -v
```



## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Please do not publish real credentials, customer data or sensitive reports in issues.

## License

MIT — see [LICENSE](LICENSE).
