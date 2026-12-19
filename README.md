# Certyard

**An MCP server for self-hosters that monitors TLS certificate expiry, DNS propagation and domain renewal dates from a local config and surfaces them as MCP resources. For homelab operators tired of discovering expired certs from users.**

<!-- THE PROBLEM: 2-3 concrete lines on the annoying thing this removes. -->

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

- **WHOIS rate limits.** Renewal dates come from live WHOIS lookups; registries throttle or block repeated queries, so frequent runs may return stale or missing data.
- **Internal-only DNS zones.** Domains that only resolve inside your network (split-horizon DNS, private zones) will appear as not propagating or unresolvable from the server's vantage point.
- **No alerting.** The server only exposes status as MCP resources; it does not send emails, webhooks or notifications on its own.
- **Single config file.** All monitored domains must be listed in the local config; there is no auto-discovery of certificates or domains.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
