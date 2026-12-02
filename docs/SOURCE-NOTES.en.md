# Source Provenance and Version Consistency

This repository is based on the user-created private plugin **`zh-songcraft-strict` version 1.0.0**. The original Skill instructions, requirements, examples, validator, and tests are preserved; bilingual documentation, CI, and usage guidance are added for the GitHub repository.

`skills/lyric-composer-strict/skill-manifest.json` originated from an earlier standalone Skill package. Its `installation_status: packaged-not-installed` is a **historical packaging-stage marker**, not a live reading of the current account's installed plugin status. Current installation status must be verified in the plugin interface. This metadata is not the canonical root `plugin.json` status.

Pushing source code to GitHub and releasing an updated private account plugin are independent actions. Repository changes are not automatically applied to a previously installed plugin; the corresponding plugin update/release process is required.
