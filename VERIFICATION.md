# Verification Log

Initial local preparation record. This does not represent a company PC Copilot run.

- Date: 2026-12-01 (Asia/Tokyo)
- Copilot product / web reference setting: Not checked; requires the company PC environment
- Blender version / execution: Not checked; Blender was not launched
- GitHub repository URL: Not assigned; no remote is configured in this workspace
- Security constraints: No authentication, private repository, or company environment was accessed

| ID | Verification item | Result | Notes |
|---|---|---|---|
| 01 | GitHub access | 未実施 | No repository URL or Git remote is configured. A public web search did not establish a matching repository. |
| 02 | Markdown retrieval | PARTIAL | Local README contains `BMT-7391-XK` and Version `1.0`; retrieval by Copilot from GitHub was not tested. |
| 03 | JSON retrieval | PARTIAL | Local catalog and material JSON parse and contain the specified values; Copilot retrieval was not tested. |
| 04 | Python retrieval | PARTIAL | Local script matches the supplied sample; Copilot retrieval was not tested. |
| 05 | Cross-file reference | PARTIAL | Catalog points MAT-001 to the material JSON and generator script; Copilot cross-file retrieval was not tested. |
| 06 | Updated information retrieval | 未実施 | No GitHub publication/update or company PC refresh test was performed. |
| 07 | Blender generation | 未実施 | Script was not run in Blender. |
| 08 | Image recognition | PARTIAL | Original PNG is 256 x 256 with four solid-color quadrants; Copilot image recognition was not tested. |
| 09 | Image file retrieval | PARTIAL | Local PNG exists; SHA-256: `6F3145757D7888309AD4D0A8B3A5B9997C46D0B4ACC325E7B985F5F106008518`. Company-side retrieval and hash comparison were not tested. |
| 10 | Private repository | 未実施 | No private repository or authentication was accessed. |

## Local checks performed

- README verification code and version matched the supplied sample.
- JSON catalog ID and all material parameter values matched the supplied sample.
- PNG signature and dimensions were checked; dimensions are 256 x 256.
- Public web search for the verification code did not establish a matching existing repository. This search is not a definitive repository name availability check.
