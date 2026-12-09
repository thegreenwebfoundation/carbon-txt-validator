# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Fixed, Changed, Added, Removed, Fixed, Security

## Unreleased

## [0.0.35]

### Fixed
 - Fixed a regression in the github deploy workflow

## [0.0.34]

### fixed
 - Deployment process is now triggered by a pypi release to keep the hosted API in sync.

## [0.0.33]

### Fixed
 - json-schema dependencies now correctly marked as optional in the "dist" group.

## [0.0.32]

### Added
 - DIST file parser plugin for 'measurement-data' disclosures in DIST json (https://dist.greenweb.org) format

## [0.0.31]

### Security
 - Updated dependencies to latest versions to patch security vulnerabilities

## [0.0.30]

### Fixed
- Validator now reports an error if certificaiton ID is malformed

## [0.0.29]

### Added
- Syntax v0.6 - This includes the new "measurement-data" disclosure document type, optional disclosure descriptions, and support for certification schemes.
- The finder now logs all http requests made with response codes, for ease of debugging issues with anti-scraping firewalls in production.

## [0.0.28]

### Fixed

- Added checks for csrd_report doctypes - we now gracefully recover when a csrd_report doctype points to a resource that is not actually a ESEF formatted CSRD report. #136

### Added

- ADR-05 documenting the decision and tradeoffs for splitting optional dependencies into extras `[csrd]` and `[web]`.
- `scripts/verify_extras.py` for manual verification of each install variant (core, `[csrd]`, `[web]`, `[all]`).

### Changed

- **BREAKING**: Dependencies have been split into optional extras. The base `carbon-txt` package now installs only core dependencies (~22 MB). The web server (`carbon-txt serve`) requires the `[web]` extra, CSRD report processing requires the `[csrd]` extra, and AI model card parsing require the `[ai_model_cards]` extra.
- **BREAKING**: `GreenwebCSRDProcessor` is no longer exported from `carbon_txt.processors`. Import it directly from `carbon_txt.processors.csrd_document` instead.
- **BREAKING**: `GreenwebAIModelCardProcessor` is no longer exported from `carbon_txt.processors`. Import it directly from `carbon_txt.processors.ai_model_card` instead.
- Replaced `django-environ` with `os.environ` in the core CLI for reading plugin configuration, removing the Django dependency from the core install.
- Migrated `[tool.uv] dev-dependencies` to the modern `[dependency-groups] dev` format (PEP 735).
- Moved `django-stubs[compatible-mypy]` from the `[web]` extra into the `dev` dependency group.

### Fixed

- `docs/conf.py` path resolution bug when building documentation outside the project root.

## [0.0.27]

### Fixed

 - A couple of incompatibilities with python 3.11 crept in as our CI wasn't actually testing with the correct python version. This broke compatibility when
   upgrading the dependency in the admin portal. We've fixed both the CI config and the underlying bugs in this release.

## [0.0.26]

### Added
 - Syntax v0.5 with 'ai-model-card'
 - Model card parser plugin

## [0.0.25]

### Added
 - `build_carbontxt_file` helper method to support programmatic creation of carbon.txt files.
 - `save_toml` and `to_toml` methods on CarbonTxtFile for serialization of carbon.txt files.
 - Additional documentation on use of the carbon.txt validator as a python library

## [0.0.24]

### Fixed

 - The version 0.3 and 0.4 syntax makes use of generic class types, and we used a syntax (PEP-695) for these which is only present in python 3.12 and above, breaking the library in python 3.11. We have fixed this, using the older, PEP-484 syntax, to restore compatibility

## [0.0.23]

### Fixed

 - The `source` column on the `ValidationLogEntry` table was missing a `max_length` which causes problems on MySQL databases - this adds it and rewrites the migration to add it to the db.


## [0.0.22]

### Added

 - Ability to specify a `source` for `ValidationLogEntry` records, enabling us to log validations in the GWF platform as well as the validator API.

## [0.0.21]

### Added

 - Support for carbon.txt Syntax v0.4 - optional title attribute in disclosures

## [0.0.20]

### Added

 - Support for carbon.txt Syntax v0.3, including version numbers, last_updated date and valid_until date for Disclosures
 - Addition of "version" paremeter to schema endpoint and command in order to get the schema for a specific syntax version

## [0.0.19]

### Added

 - Add special case fallback lookup for www. subdomains, as detailed in ADR 04

## [0.0.18]

### Added

 - Add optional http_user_agent argument to FileFinder and CarbonTxtValidator class, applied to all HTTP calls made.

## [0.0.17]

### Added

 - Add http_timeout argument to FileFinder and CarbonTxtValidator class, defaulting to 5 seconds, and applied to all HTTP calls made.

## [0.0.16]

###  Added
 - Expose delegation method on domain endpoint.
 - Add distinguish between failing 200 and 404 responses
 - Add handling HTML served at example.org/carbon.txt

### Changed
 - Ensure DNS record delegation takes priority

### Fixed
 - add pyright config to get rid of spurious typecheck warnings
 - Stop the CI double runs
 - Add github action for deploying the service


## [0.0.15]

### Changed

 - Use of 'Via' HTTP header and `carbon-txt` DNS TXT record deprecated in favour of new `Carbon-Txt-Location` HTTP header and `carbon-txt-location` DNS TXT record.
 - Formalise the order of priority in carbon.txt domain lookups: Local file in root, followed by local file in `.well-known`, followed by DNS TXT record, followed by HTTP Header.
 - Ensure that checks for a specific carbon.txt URL do not follow the domain delegation lookup logic

## [0.0.14]


### Added

- Logging of validation requests in the API to database and stdout
- API endpoint for validation of domains
- Sample output for issue 8 raised by Andy
- Extra documentation for creating external plugin

### Changed

- Never follow redirection when validating a URL
- Update our plugin listings, and remove duplicate tutorial
- Update docs, linking to new site
- Tidy up docs on the GreenwebCSRD processor
- Replace Credentials with Disclosures

### Fixed

- Fix readthedocs build script
  Use HTTP and DNS mocks in test suite

## [0.0.13]

### Changed

- Refactor the CSRD Processor for easier plugins
- Tidy up logging so it's in one file

## [0.0.12]

### Added

- Add new defaults for seeing logger output
- Add safer loading of plugins
- Add a guidance and screenshots for using Bruno for GUI API tests
- Add example Bruno tests
- Add the ESRS excel file with our data name mappings
- Add first pass at docs on using bundled plugins
- Add first class and test for parsing CSRD files
- Add exploration of fetching values from online CSRD report
- Add missing Apache license

### Changed

- Update docs to flesh out usage instructions
- Update pre-commit hooks to 0.5.0 and Ruff to 0.8.0
- Update tests and code for name change
- Rework the docs for people using validator
- Update API to return sanitized error notifications
- Update marimo demo to for choosing different datapoints

### Fixed

- Fix case of handling multiple validation errors

## [0.0.11]

### Added

- Add architecture docs for how the validator is built [#7e39de2](https://github.com/thegreenwebfoundation/carbon-txt-validator/commit/7e39de25f96d439b03a4a907337a6110a5affd11)
- Add new Validator class that wraps the behaviour exposed to the CLI and API, making it more consistent [#34](https://github.com/thegreenwebfoundation/carbon-txt-validator/pull/34)
- Add new logging behaviour in the validator [#20](https://github.com/thegreenwebfoundation/carbon-txt-validator/issue/20)
- Add new API checker notebook [#35](https://github.com/thegreenwebfoundation/carbon-txt-validator/pull/35)

### Changed

- Refactored the Finder and TOML Parser classes, so that the Finder is always responsible for fetching files, and the Validator responsible for parsing strings and datastructures [#34](https://github.com/thegreenwebfoundation/carbon-txt-validator/pull/34)

### Fixed

- Fix handling of non TOML responses when carbon.txt files are served [#33](https://github.com/thegreenwebfoundation/carbon-txt-validator/pull/33)

## [0.0.10]

### Added

- Extra details in the runbook section of the docs for operating the carbon.txt API server

### Fixed

- Fix mismatch between API and CLI responses for certain lookups [#31](https://github.com/thegreenwebfoundation/carbon-txt-validator/issues/30git)

## [0.0.9]

### Fixed

- Fix ordering of optional params when used with Granian webserver

## [0.0.8]

### Changed

- Switch to using more detailed exceptions

### Added

- Add support for generating JSON Schema representation with CLI and API
- Add support for using Sentry to track exceptions, performance and so on.
- Add github action for automated publishing of releases to Pypi

### Fixed

- Respect the provided `port` and `host` values with `carbon-txt serve` [#27](https://github.com/thegreenwebfoundation/carbon-txt-validator/issues/27)



## [0.0.7]

### Added

- First release using the formal changelog
