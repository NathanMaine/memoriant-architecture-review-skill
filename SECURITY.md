# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | Yes       |

## Scope

`memoriant-architecture-review-skill` is a Claude Code plugin that reads architecture brief files and writes review JSON files and JSONL evidence records. It contains no executable server code, no authentication logic, and no credential handling.

## What This Plugin Does

- Reads architecture brief YAML files from the local filesystem.
- Generates structured review documents (JSON and Markdown).
- Appends evidence records to a local JSONL file.

It does **not**:
- Send briefs or review content anywhere itself. They are processed by the model provider of the coding assistant you use, under that provider's terms.
- Require any credentials of its own.
- Execute code from the reviewed architecture.
- Make network requests of its own.

## Credential Handling

The plugin reads no API keys or other credentials.

## Reporting a Vulnerability

If you discover a security concern in this plugin — for example, a path traversal issue in brief loading, prompt injection in the skill instruction files, or improper handling of the LLM API key — please report it responsibly.

**Contact:** Open a [GitHub Security Advisory](https://github.com/NathanMaine/memoriant-architecture-review-skill/security/advisories/new) on this repository.

Please include:
- A clear description of the issue.
- Steps to reproduce.
- The potential impact.

Do not open a public issue for security vulnerabilities.

## Response Timeline

- Acknowledgement within 5 business days.
- Assessment and patch (if warranted) within 30 days.

## Audit Notes

All skill and agent definitions in this plugin are plain Markdown files. They contain no executable code, no shell scripts, no binary blobs, and no network-facing logic. They are safe to audit as plain text.
