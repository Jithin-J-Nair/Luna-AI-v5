# Security policy

## Reporting a vulnerability

Report security issues privately through GitHub Security Advisories. On this repository, open the **Security** tab and choose **Report a vulnerability**:

<https://github.com/Jithin-J-Nair/Luna-AI-v5/security/advisories/new>

Do not open a public issue, pull request, or discussion for a vulnerability. There is no security email address.

Include what you can: the area of the code, the steps that trigger the problem, and the impact you expect. The maintainer will reply on the advisory. Please give them a chance to look before you write about it in public.

## What this covers

LUNA can drive a desktop, read files, and hold API keys in `config/api_keys.json`. A report is in scope when it shows a way for untrusted input (a web page, a chat, a file, a dashboard request) to cause an action the user did not confirm, or when it exposes keys, the dashboard pairing secret, or the TLS private key under `config/certs/`.

The phone dashboard listens for a phone on the network where you run it. If the report is about how widely that socket listens, include the bind address.
