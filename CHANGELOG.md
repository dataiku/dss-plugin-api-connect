# Changelog

## [Version 1.9.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.9.0) - Security fix - 2026-12-29

- Upgrade Requests to 2.33.1 to fix security issues.
- Removed PYTHON38 and PYTHON39 interpreters

## [Version 1.8.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.8.0) - Security fix - 2026-12-01

- Upgrade Requests to 2.32.4 to fix security issues. Breaking change: dropped support for Python 3.6 and 3.7

## [Version 1.7.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.7.0) - Feature - 2026-11-09

- Added Cobuild support to the API Connect datasets

## [Version 1.6.3](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.6.3) - Bugfix - 2026-10-26

- Fix OOM issues with recipe

## [Version 1.6.2](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.6.2) - Security fix - 2026-10-25

- Update Brotli to 1.2.1

## [Version 1.6.1](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.6.1) - Feature and bugfix - 2026-07-27

- Fix templating for multiform body
- Adding a configurable retry for several HTTP errors
- Fix issue with empty cell(s) in bigint columns of the recipe's input dataset
- Adding support for cursor based pagination

## Version 1.6.0 - Enhancement release - 2026-08-20

- Added supported Python versions: 3.12, 3.13, 3.14
- Bumps Brotli 1.0.9 to 1.2.0
- Sets setuptools<82.0.0

## Version 1.5.0 - Feature - 2026-08-19

- Added Cobuild support to the API Connect recipe

## [Version 1.4.2](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.4.2) - Bugfix - 2026-07-22

- Remove user's 'Other credentials' from recipe's logs

## [Version 1.4.1](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.4.1) - Bugfix - 2026-07-01

- Update the codenv requirements for NTLM access

## [Version 1.4.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.4.0) - Feature and bugfix - 2026-06-10

- Adding support of multipart form data
- Adding support for refresh token rotation
- Adding auto refresh of access token (for DSS 14.5 and above)
- Fixing possible double slash issues with `next page` pagination mode in relative URL mode
- Fixing dataset issue with empty returns from post

## [Version 1.3.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.3.0) - Feature - 2026-02-18

- Detecting dialect for better csv decoding
- Adding mutual TLS authentication
- Fixing duplication of last line in csv APIs using the recipe
- Dumping API's response as a last resort

## [Version 1.2.6](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.6) - Feature - 2025-09-24

- Add "recipesCategory" parameter so that the API connect recipe is categorized as a Visual recipe in the right hand panel

## [Version 1.2.5](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.5) - Bugfix release - 2025-02-28

- Fix issue with variables columns renaming

## [Version 1.2.4](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.4) - Feature and bugfix release - 2025-02-18

- Fix xml decoding for content type application/rss+xml
- Let use the *Other credentials* stored in the user's profile
- Prevent recipe from inferring its input data types
- Allow query strings to have same key, different values

## [Version 1.2.3](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.3) - Feature and bugfix release - 2024-11-25

- Fix xml decoding for content type application/atom+xml
- Dump returned content that can't be decoded
- Fix: Empty cells in the recipe's input dataset now produce an empty string instead of a 'nan' string
- Fix: UTF-8 encoding of raw mode body

## [Version 1.2.2](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.2) - Feature release - 2024-02-14

- Handle XML and CSV endpoints
- Add secure SSO preset
- Add secure username / password preset

## [Version 1.2.1](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.1) - Bugfix release - 2023-12-13

- Fix the `Add an error column` error behaviour on the recipe
- Code-env descriptor for DSS 12

## [Version 1.1.5](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.1.5) - Bugfix release - 2023-12-13

- Fix the `Add an error column` error behaviour on the recipe
- Code-env descriptor for DSS 11

## [Version 1.2.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.2.0) - Feature and bugfix release - 2023-05-31

- Add Brotli compression
- Faster recurring calls
- dku_error column kept at all time in API-Connect recipe output schema
- Add XML to JSON conversion
- Add CSV decoding
- Updated code-env descriptor for DSS 12

## [Version 1.1.4](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.1.4) - Feature and bugfix release - 2023-02-28

- Add Brotli compression
- Faster recurring calls
- dku_error column kept at all time in API-Connect recipe output schema

## [Version 1.1.3](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.1.3) - Bugfix release - 2023-04-18

- Updated code-env descriptor for DSS 12

## [Version 1.1.2](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.1.2) - Bugfix release - 2022-10-19

- Fix for last page of RFC5988 pagination triggering loop condtion
- Fix for RFC5988 pagination taking priority on other modes
- Improved pagination logs
- Improved error message upon receiving non JSON material

## [Version 1.1.1](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.1.1) - Feature release - 2022-09-22

- Handling relative URLs in paginated APIs

## [Version 1.1.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.1.0) - Feature and bugfix release - 2022-09-15

- Handling Offset pagination on APIs returning an array
- Fix throttling calculation
- Allow dots in `Key to next request URL`
- Add NTLM authentication

## [Version 1.0.6](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.6) - Feature and bugfix release - 2022-05-19

- Add "Follow authorization header" option
- Fix for RFC5988 pagination

## [Version 1.0.5](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.5) - Bugfix release - 2022-03-30

- Fix use of "Next page pagination" with short extraction path

## [Version 1.0.4](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.4) - Bugfix release - 2021-12-14

- Fix use of "Next page pagination" in combination with extraction path
- Extraction path added to recipe

## [Version 1.0.3](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.3) - Bugfix and feature release - 2021-11-23

- Fixes error raised on HTTP 204 status codes
- Adds requests performance indicator to output datasets
- Data extraction key is replaced by a path
- Fixes JSON formatting issues
- Implements RFC5988 for pagination

## [Version 1.0.2](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.2) - Bugfix release - 2021-05-25

- Fixed recipe ignoring the selected http_method

## [Version 1.0.1](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.1) - Bugfix release - 2021-05-03

- Fixed the "Per page" pagination mode

## [Version 1.0.0](https://github.com/dataiku/dss-plugin-api-connect/releases/tag/v1.0.0) - Initial release - 2021-04-14

- Initial release
- Retrieve data from 3rd party API by describing URL, headers, query parameters and authentication with templates
- Custom Dataset for simple data retrievals
- Custom Recipe using an input dataset as variables for your templates
- Implements basic authentication, bearer token, API key
