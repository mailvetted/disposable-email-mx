# Disposable email MX servers

[![Update data](https://github.com/mailvetted/disposable-email-mx/actions/workflows/update-data.yml/badge.svg)](https://github.com/mailvetted/disposable-email-mx/actions/workflows/update-data.yml)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-blue)](LICENSE-DATA)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green)](LICENSE)

A list of the **inbound mail servers (MX) used by disposable / temporary email services**, plus a list of
**role-based address prefixes** (`info@`, `support@`, and Turkish ones like `destek@`, `muhasebe@`).

Domain blocklists can't keep up anymore: many temporary-mail services hand every visitor a brand-new domain or a
random subdomain. Their mail server, however, stays the same. Checking the MX record catches addresses whose
domain is on no list yet.

```
x7k2q@kingdais.com  →  MX: mail.wallywatts.com  →  listed  →  disposable
```

## Files

| File | What's inside |
| --- | --- |
| [`data/disposable-email-mx.txt`](data/disposable-email-mx.txt) | One MX host per line |
| [`data/disposable-email-mx.json`](data/disposable-email-mx.json) | Same hosts, with how many known disposable domains used each one in our scan |
| [`data/role-prefixes.txt`](data/role-prefixes.txt) | Role-based local parts, one per line |
| [`data/role-prefixes.json`](data/role-prefixes.json) | Same, tagged `en` or `tr` |

Raw URL for your code:
`https://raw.githubusercontent.com/mailvetted/disposable-email-mx/main/data/disposable-email-mx.txt`

## How to match

An address is disposable when **any MX host of its domain equals a listed host, or ends with `.` + a listed host**.

```python
mx_host == listed or mx_host.endswith("." + listed)
```

Ready-to-run examples: [Python](examples/is_disposable.py) · [Node.js](examples/isDisposable.mjs)

## How the list is built

We resolved the MX records of ~11,700 known disposable domains (from the community-maintained
[disposable-email-domains](https://github.com/disposable-email-domains/disposable-email-domains) list) and kept only
servers that clearly belong to a temporary-mail service.

**Deliberately excluded:** general hosting and forwarding providers that real businesses also use
(Google, Microsoft, Cloudflare, Zoho, Mailgun, OVH, Namecheap, ImprovMX and similar). Blocking those would reject
real customers. If you spot a false positive, please [open an issue](../../issues).

This list complements domain blocklists; it doesn't replace them. Use both.

## Updates

A GitHub Action pulls the current list from [mailvetted.com/open-data](https://mailvetted.com/open-data) every day
and commits when something changed. Watch the repository or check the commit history.

## Need more than a list?

A list tells you an address is *temporary*. It can't tell you whether `jane@company.com` **exists**, is a catch-all,
or is a spam trap. [Mailvetted](https://mailvetted.com) checks that over SMTP in one API call
([docs](https://mailvetted.com/docs/api)); you can also try the free [email checker](https://mailvetted.com/tools/email-checker).

## License

Data: [CC BY 4.0](LICENSE-DATA). Please credit "Mailvetted (mailvetted.com)".
Example code: [MIT](LICENSE).
