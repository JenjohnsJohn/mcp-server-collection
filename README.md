# mcp-server-collection

Run two small local MCP servers for text and duration tools.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
```

## Example

Use a fresh Python 3.12 environment. Launch `python servers.py text` or `python servers.py duration` from an MCP client using stdio. The text tool counts whitespace-delimited words. The duration tool maps 90 seconds to 1 minute and 30 seconds. No external model calls.

## Limitations

The tests cover registration and the underlying functions. No remote transport, credential handling or persistent state. Only use trusted local clients.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
