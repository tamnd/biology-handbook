# Security

This repository holds the text of the handbook, the figure programs, the Go simulations, the data scripts and the code examples. It has no server code and no secrets.

## Report a problem in private

Use the "Report a vulnerability" button on the Security tab of this repository. Only the owner sees the report. Use this channel for the two kinds of problem below, and do not open a public issue for them.

### Unsafe code or a secret

A figure program, a simulation or a data script that runs unsafe code or downloads from an unsafe place, or a file that contains a secret. Give the file, the commit and the steps to see the problem.

### A text that can help someone to do harm

A passage, a figure, a piece of code, a data file or a link that could help someone to obtain, make, strengthen or spread a pathogen or a toxin. Name the file and the heading only. Do not explain in the report how someone could use the passage.

We take the passage down first and discuss it after that. The change note says "removed under the content policy" and does not describe the passage. The policy is in [docs/content-policy.md](docs/content-policy.md).

We answer within seven days. We fix a confirmed problem in the next patch release.

## Safety of the labs

A lab that can hurt someone is not a security problem, but it is urgent. Open an issue with the "Safety" template as soon as you see it. We answer it before other issues, and we take the lab out of the next release until it is safe.

## Scope

The tools that read this repository (the builder `bhb`, the figure package and the templates) are in tamnd/biology-agent. Report a problem in the tools there.

An error in the biology is not a security problem: open an issue with the "Doubt" template or the "Fix" template.
