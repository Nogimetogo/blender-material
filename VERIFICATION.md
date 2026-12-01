# Verification Log

Record of the local setup and public repository upload. Company PC Copilot and Blender checks remain separate and have not been run.

- Date: 2026-12-01 (Asia/Tokyo)
- Copilot product / web reference setting: Not checked; requires the company PC environment
- Blender version / execution: Not checked; Blender was not launched
- Public GitHub repository: https://github.com/Nogimetoto/blender-material
- Material upload commit: `b77c8a5` (`Add five test materials`)
- Uploaded: 43 files, approximately 92.5 MB total; five catalog entries (one original synthetic test and four ambientCG CC0 materials)
- Security / licensing: No credentials or private repository data included. Poliigon files were excluded. The four ambientCG USD files identify their source and CC0 1.0 license.

| ID | Verification item | Result | Notes |
|---|---|---|---|
| 01 | GitHub access | PARTIAL | Public repository confirmed. GitHub connector fetched README and catalog; company PC Copilot access remains untested. |
| 02 | Markdown retrieval | PARTIAL | README fetched from GitHub; Verification Code `BMT-7391-XK` and Version `1.0` are present. Copilot retrieval remains untested. |
| 03 | JSON retrieval | PARTIAL | `catalog.json` fetched from GitHub with five material records. Copilot retrieval remains untested. |
| 04 | Python retrieval | PARTIAL | Script is in the pushed commit; company PC Copilot retrieval and exact-output comparison remain untested. |
| 05 | Cross-file reference | PARTIAL | Catalog maps MAT-001 through MAT-005 to their data or material folders. Copilot cross-file retrieval remains untested. |
| 06 | Updated information retrieval | 未実施 | No README update-and-refresh test from the company PC has been performed. |
| 07 | Blender generation | 未実施 | Script was not run in Blender. |
| 08 | Image recognition | PARTIAL | Local original PNG is 256 x 256 with four solid-color quadrants; Copilot recognition remains untested. |
| 09 | Image file retrieval | PARTIAL | GitHub connector retrieved `textures/test_texture.png`; remote bytes matched the local file. Local SHA-256: `6F3145757D7888309AD4D0A8B3A5B9997C46D0B4ACC325E7B985F5F106008518`. Company PC retrieval and comparison remain untested. |
| 10 | Private repository | 未実施 | No private repository or authentication test was performed. |

## Local checks performed

- README verification code and version matched the supplied sample.
- JSON catalog contains five material entries; the original Test Concrete settings were retained.
- PNG signature and dimensions were checked; dimensions are 256 x 256.
- Remote README, catalog, and ambientCG USD file were fetched from the public repository.
- Remote test PNG base64 matched the local file byte-for-byte.
- The local repository is clean after pushing the upload commit.

