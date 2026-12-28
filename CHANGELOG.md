# Changelog

## [v1.6.4](https://github.com/geertmeersman/aa_drink/tree/v1.6.4) (2026-12-28)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.6.3...v1.6.4)

**Merged pull requests:**

- fix: prevent swallowing AbortFlow and handle 429/5xx during login [\#18](https://github.com/geertmeersman/aa_drink/pull/18) ([geertmeersman](https://github.com/geertmeersman))
- chore\(deps\): bump release-drafter/release-drafter from 7 to 8 [\#17](https://github.com/geertmeersman/aa_drink/pull/17) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v1.6.3](https://github.com/geertmeersman/aa_drink/tree/v1.6.3) (2026-12-21)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.6.2...v1.6.3)

**Merged pull requests:**

- fix: add async\_remove\_entry to clean up store when config entry is deleted [\#16](https://github.com/geertmeersman/aa_drink/pull/16) ([geertmeersman](https://github.com/geertmeersman))

## [v1.6.2](https://github.com/geertmeersman/aa_drink/tree/v1.6.2) (2026-12-15)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.6.1...v1.6.2)

**Merged pull requests:**

- fix: log blueprint user-edit skip as debug instead of warning [\#15](https://github.com/geertmeersman/aa_drink/pull/15) ([geertmeersman](https://github.com/geertmeersman))

## [v1.6.1](https://github.com/geertmeersman/aa_drink/tree/v1.6.1) (2026-12-15)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.6.0...v1.6.1)

## [v1.6.0](https://github.com/geertmeersman/aa_drink/tree/v1.6.0) (2026-12-15)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.5.0...v1.6.0)

**Merged pull requests:**

- feat: add refresh button to trigger data update [\#14](https://github.com/geertmeersman/aa_drink/pull/14) ([geertmeersman](https://github.com/geertmeersman))
- fix: preserve user-edited blueprints on update [\#13](https://github.com/geertmeersman/aa_drink/pull/13) ([geertmeersman](https://github.com/geertmeersman))

## [v1.5.0](https://github.com/geertmeersman/aa_drink/tree/v1.5.0) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.4.0...v1.5.0)

**Merged pull requests:**

- fix: address Frenck review [\#12](https://github.com/geertmeersman/aa_drink/pull/12) ([geertmeersman](https://github.com/geertmeersman))
- feat: update blueprint if content has changed [\#11](https://github.com/geertmeersman/aa_drink/pull/11) ([geertmeersman](https://github.com/geertmeersman))

## [v1.4.0](https://github.com/geertmeersman/aa_drink/tree/v1.4.0) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.3.2...v1.4.0)

**Merged pull requests:**

- feat: auto-install blueprints to HA blueprints folder on startup [\#10](https://github.com/geertmeersman/aa_drink/pull/10) ([geertmeersman](https://github.com/geertmeersman))

## [v1.3.2](https://github.com/geertmeersman/aa_drink/tree/v1.3.2) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.3.1...v1.3.2)

**Merged pull requests:**

- fix: correct release workflow step order and use release-drafter tag output [\#9](https://github.com/geertmeersman/aa_drink/pull/9) ([geertmeersman](https://github.com/geertmeersman))

## [v1.3.1](https://github.com/geertmeersman/aa_drink/tree/v1.3.1) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.3.0...v1.3.1)

**Merged pull requests:**

- fix: include blueprints directory in release zip [\#8](https://github.com/geertmeersman/aa_drink/pull/8) ([geertmeersman](https://github.com/geertmeersman))

## [v1.3.0](https://github.com/geertmeersman/aa_drink/tree/v1.3.0) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.2.0...v1.3.0)

**Merged pull requests:**

- feat: add translations for EN/NL/FR/DE and use translation\_key for entities [\#7](https://github.com/geertmeersman/aa_drink/pull/7) ([geertmeersman](https://github.com/geertmeersman))
- feat: add auto-claim blueprint [\#6](https://github.com/geertmeersman/aa_drink/pull/6) ([geertmeersman](https://github.com/geertmeersman))

## [v1.2.0](https://github.com/geertmeersman/aa_drink/tree/v1.2.0) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.1.0...v1.2.0)

**Merged pull requests:**

- feat: optimistic UI update from claim response + background sync [\#5](https://github.com/geertmeersman/aa_drink/pull/5) ([geertmeersman](https://github.com/geertmeersman))

## [v1.1.0](https://github.com/geertmeersman/aa_drink/tree/v1.1.0) (2026-12-12)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.0.1...v1.1.0)

**Merged pull requests:**

- fix: add CSRF token and re-login before claiming activities [\#4](https://github.com/geertmeersman/aa_drink/pull/4) ([geertmeersman](https://github.com/geertmeersman))
- fix: set minimum HA version 2025.12.0 in manifest, remove VERSION file [\#3](https://github.com/geertmeersman/aa_drink/pull/3) ([geertmeersman](https://github.com/geertmeersman))
- feat: implement claim activities functionality in AA Drink integration [\#2](https://github.com/geertmeersman/aa_drink/pull/2) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.1](https://github.com/geertmeersman/aa_drink/tree/v1.0.1) (2026-12-08)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v1.0.0...v1.0.1)

**Merged pull requests:**

- fix: replace deprecated UNDEFINED with Undefined from homeassistant.helpers.typing [\#1](https://github.com/geertmeersman/aa_drink/pull/1) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.0](https://github.com/geertmeersman/aa_drink/tree/v1.0.0) (2026-12-08)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/v0.0.1...v1.0.0)

## [v0.0.1](https://github.com/geertmeersman/aa_drink/tree/v0.0.1) (2026-12-08)

[Full Changelog](https://github.com/geertmeersman/aa_drink/compare/b3fd0aa050a6e715b8bc4f602155dcbd7a413aac...v0.0.1)



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
