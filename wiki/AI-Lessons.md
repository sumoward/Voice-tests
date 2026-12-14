# AI Lessons Learned — Voice-tests (Dalefarm3)

This page captures what I learned while building, modernizing, and testing **Voice-tests** with AI coding tools.

## Key Takeaways

- Refreshing a legacy VoiceArtisan project with AI focused on adding offline validation checks without breaking historical terminal workflows.
- Documenting the relationship between core VoiceLink modules and experimental Dalefarm3 overrides made the codebase understandable years later.
- Offline syntax and structure checks in CI provide safety even when physical Vocollect hardware is unavailable.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
