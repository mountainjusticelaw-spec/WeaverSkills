# License guide for skill reuse

Practical guidance, not legal advice. When the stakes are high or the terms are unusual, ask the owner for a decision.

| License | Typical obligations when copying or adapting | Firm default |
|---|---|---|
| MIT, BSD, ISC | Keep copyright and license notice | Retrieve |
| Apache-2.0 | Keep license and notices; state changes in modified files | Retrieve; record changes |
| CC-BY-4.0 | Attribute; indicate changes | Retrieve for reference text |
| CC-BY-SA-4.0 | Attribute; adaptations must carry the same license (share-alike) | Decision first |
| CC0, Unlicense | Public-domain dedication; no conditions | Retrieve; record the source anyway |
| MPL-2.0 | File-level copyleft for modified files | Decision first |
| GPL, AGPL | Strong copyleft on distribution or network use | Decision first; usually reference only |
| Source-available or custom terms | Read the terms; often no redistribution | Reference only unless a decision permits |
| None stated | All rights reserved by default | Do not retrieve; reference or write our own |

## Common traps

- Root license absent but per-folder licenses present: the folder governs.
- Root license present, folder contains copied third-party documentation: that file may not be covered.
- A README describing the license is not the license; find the license file.
- A catalog or marketplace license field is not the license either: it can be blank when a license exists, or wrong. Read the file at the pinned revision.
- A skill that bundles text from elsewhere (official documentation, cheat sheets, standards) may carry that source's license, including share-alike terms, inside a permissively licensed folder.
- Licenses can change between revisions; check at the SHA being retrieved.
