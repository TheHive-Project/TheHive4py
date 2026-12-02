[//]: # (Style hack to limit ToC depth as it is not supported via in-file configuration)
[//]: # (More details: https://github.com/squidfunk/mkdocs-material/discussions/2532)
<style>
  .md-sidebar--secondary .md-nav__list .md-nav__list {
    display: none
  }
</style>
## 2.2.0 (2026-12-02)

### Added
* [#564](https://github.com/TheHive-Project/TheHive4py/issues/564) - Add describe endpoint by [@Kamforka](https://github.com/Kamforka) in [#571](https://github.com/TheHive-Project/TheHive4py/pull/571)
* [#565](https://github.com/TheHive-Project/TheHive4py/issues/565) - Add alert status endpoint by [@Kamforka](https://github.com/Kamforka) in [#570](https://github.com/TheHive-Project/TheHive4py/pull/570)
* [#566](https://github.com/TheHive-Project/TheHive4py/issues/566) - Add case status endpoint by [@Kamforka](https://github.com/Kamforka) in [#573](https://github.com/TheHive-Project/TheHive4py/pull/573)
* [#574](https://github.com/TheHive-Project/TheHive4py/issues/574) - Add support for Python 3.15 by [@Kamforka](https://github.com/Kamforka) in [#578](https://github.com/TheHive-Project/TheHive4py/pull/578)
* [#582](https://github.com/TheHive-Project/TheHive4py/issues/582) - Add cortex.get_responder_action method by [@Kamforka](https://github.com/Kamforka) in [#584](https://github.com/TheHive-Project/TheHive4py/pull/584)
### Changed
* [#559](https://github.com/TheHive-Project/TheHive4py/issues/559) - Allow custom case statuses by [@Kamforka](https://github.com/Kamforka)  in [#560](https://github.com/TheHive-Project/TheHive4py/pull/560)
* [#539](https://github.com/TheHive-Project/TheHive4py/issues/539) - Switch from optional dependencies to dependency groups by [@Kamforka](https://github.com/Kamforka) in [#575](https://github.com/TheHive-Project/TheHive4py/pull/575)
### Deprecated
* [#559](https://github.com/TheHive-Project/TheHive4py/issues/559) - Deprecate CaseStatus and CaseStatusValue in favour of plain strings by [@Kamforka](https://github.com/Kamforka) in [#560](https://github.com/TheHive-Project/TheHive4py/pull/560)
* [#562](https://github.com/TheHive-Project/TheHive4py/issues/562) - Deprecate Python 3.10 due to end of life by [@Kamforka](https://github.com/Kamforka) in [#563](https://github.com/TheHive-Project/TheHive4py/pull/563)
### Fixed
* [#544](https://github.com/TheHive-Project/TheHive4py/issues/544) - Pin ruff rule selection to legacy defaults by [@Kamforka](https://github.com/Kamforka) in [#545](https://github.com/TheHive-Project/TheHive4py/pull/545)
* [#581](https://github.com/TheHive-Project/TheHive4py/issues/581) - Fix cortex.OutputResponderAction type hint by [@Kamforka](https://github.com/Kamforka) in [#585](https://github.com/TheHive-Project/TheHive4py/pull/585)
### Other
* [#542](https://github.com/TheHive-Project/TheHive4py/issues/542) - Introduce experimental OpenCode agent workflow for agent-ready issues by [@Kamforka](https://github.com/Kamforka) in [#543](https://github.com/TheHive-Project/TheHive4py/pull/543)
* [#551](https://github.com/TheHive-Project/TheHive4py/issues/551) - Add integration test upgrade issue template and expose THEHIVE_VERSION in conftest by [@Kamforka](https://github.com/Kamforka) in [#552](https://github.com/TheHive-Project/TheHive4py/pull/552)
* [#551](https://github.com/TheHive-Project/TheHive4py/issues/551) - Add Python version deprecation issue template by [@Kamforka](https://github.com/Kamforka) in [#561](https://github.com/TheHive-Project/TheHive4py/pull/561)
* [#569](https://github.com/TheHive-Project/TheHive4py/issues/569) - Use TheHive 5.8.2 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#572](https://github.com/TheHive-Project/TheHive4py/pull/572)

**Full Changelog**: [2.1.0...2.2.0](https://github.com/TheHive-Project/TheHive4py/compare/2.1.0...2.2.0)

## 2.1.0 (2026-06-12)

### Changed
* [#536](https://github.com/TheHive-Project/TheHive4py/issues/536) - Align type hints with recent api changes of 5.6.x and 5.7.x by [@Kamforka](https://github.com/Kamforka) in [#537](https://github.com/TheHive-Project/TheHive4py/pull/537)
### Removed
* [#530](https://github.com/TheHive-Project/TheHive4py/issues/530) - Remove support for python 3.9 by [@Kamforka](https://github.com/Kamforka) in [#531](https://github.com/TheHive-Project/TheHive4py/pull/531)
### Fixed
* [#532](https://github.com/TheHive-Project/TheHive4py/issues/532) - Fix misaligned return type in case.find_pages by [@Kamforka](https://github.com/Kamforka) in [#533](https://github.com/TheHive-Project/TheHive4py/pull/533)
### Other
* [#523](https://github.com/TheHive-Project/TheHive4py/issues/523) - Use TheHive v5.5.13 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#524](https://github.com/TheHive-Project/TheHive4py/pull/524)
* [#528](https://github.com/TheHive-Project/TheHive4py/issues/528) - Use TheHive 5.7.3 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#535](https://github.com/TheHive-Project/TheHive4py/pull/535)


**Full Changelog**: [2.0.3...2.1.0](https://github.com/TheHive-Project/TheHive4py/compare/2.0.3...2.1.0)

## 2.0.3 (2025-10-29)

### Deprecated
* [#515](https://github.com/TheHive-Project/TheHive4py/issues/515) - Deprecate python 3.9 by [@Kamforka](https://github.com/Kamforka) in [#517](https://github.com/TheHive-Project/TheHive4py/pull/517)
### Other
* [#507](https://github.com/TheHive-Project/TheHive4py/issues/507) - Use TheHive v5.5.10 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#510](https://github.com/TheHive-Project/TheHive4py/pull/510)
* [#508](https://github.com/TheHive-Project/TheHive4py/issues/508) - Document case and alert comment usage by [@Kamforka](https://github.com/Kamforka) in [#512](https://github.com/TheHive-Project/TheHive4py/pull/512)
* [#358](https://github.com/TheHive-Project/TheHive4py/issues/358) - Integrate examples into the test suite by [@Kamforka](https://github.com/Kamforka) in [#513](https://github.com/TheHive-Project/TheHive4py/pull/513)
* [#509](https://github.com/TheHive-Project/TheHive4py/issues/509) - Document usage of task logs by [@Kamforka](https://github.com/Kamforka) in [#511](https://github.com/TheHive-Project/TheHive4py/pull/511)
* [#514](https://github.com/TheHive-Project/TheHive4py/issues/514) - Add python 3.14 support by [@Kamforka](https://github.com/Kamforka) in [#516](https://github.com/TheHive-Project/TheHive4py/pull/516)

**Full Changelog**: [2.0.2...2.0.3](https://github.com/TheHive-Project/TheHive4py/compare/2.0.2...2.0.3)

## 2.0.2 (2025-09-30)
### Added
* [#496](https://github.com/TheHive-Project/TheHive4py/issues/496) - Add missing `cortex.bulk_create_analyzer_jobs` and `cortex.find_analyzer_jobs` methods by [@Kamforka](https://github.com/Kamforka) in [#502](https://github.com/TheHive-Project/TheHive4py/pull/502)
### Fixed
* [#495](https://github.com/TheHive-Project/TheHive4py/issues/495) - Fix incorrectly typed properties (`assignee`, `summary`, `impactStatus`) of `case.InputUpdateCase` by [@Kamforka](https://github.com/Kamforka) in [#501](https://github.com/TheHive-Project/TheHive4py/pull/501)
* [#499](https://github.com/TheHive-Project/TheHive4py/issues/499) - Fix maltyped date properties (`_createdAt`, `_updatedAt`, `startDate`, `endDate`) in `cortex.OutputAnalyzerJob` and `cortex.OutputResponderAction` types by [@Kamforka](https://github.com/Kamforka) in [#505](https://github.com/TheHive-Project/TheHive4py/pull/505)
### Other
* [#497](https://github.com/TheHive-Project/TheHive4py/issues/497) - Use TheHive v5.5.9 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#503](https://github.com/TheHive-Project/TheHive4py/pull/503)
* [#498](https://github.com/TheHive-Project/TheHive4py/issues/498) - Test and document bulk observable creation in alerts and cases by [@Kamforka](https://github.com/Kamforka) in [#504](https://github.com/TheHive-Project/TheHive4py/pull/504)

**Full Changelog**: [2.0.1...2.0.2](https://github.com/TheHive-Project/TheHive4py/compare/2.0.1...2.0.2)

## 2.0.1 (2025-08-27)
### Added
* [#448](https://github.com/TheHive-Project/TheHive4py/issues/448) - Add `comment.find` method by [@Kamforka](https://github.com/Kamforka) in [#487](https://github.com/TheHive-Project/TheHive4py/pull/487)
* [#491](https://github.com/TheHive-Project/TheHive4py/issues/491) - Add MISP connector endpoints by [@Kamforka](https://github.com/Kamforka) in [#492](https://github.com/TheHive-Project/TheHive4py/pull/492)

### Changed
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `alert.InputAlert` and `alert.OutputAlert` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `attachment.OutputAttachment` type by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `case.InputCase`, `case.OutputCase`, `case.InputImportCase`, `case.InputApplyCaseTemplate`, `case.OutputCaseLink`, `case.OutputImportCase` and `case.InputCaseOwnerOrganisation` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `cortex.OutputAnalyzer`, `cortex.OutputResponder`, `cortex.OutputAnalyzerJob`, `cortex.OutputResponderAction`, `cortex.InputResponderAction` and  `cortex.InputAnalyzerJob` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `observable.InputObservable` and `observable.OutputObservable` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `organisation.InputBulkOrganisationLink`, `organisation.InputOrganisation` and `organisation.OutputOrganisation` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `page.InputCasePage` and `page.OutputCasePage` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `share.OutputShare` and `share.InputShare` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `task.InputTask` and `task.OutputTask` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `task_log.InputTaskLog` and `task.OutputTaskLog` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#351](https://github.com/TheHive-Project/TheHive4py/issues/351) - Update `user.InputUser`, `user.OrganisationLink`, `user.OutputOrganisationProfile`, `user.OutputUser` and `user.InputUserOrganisation` types by [@Kamforka](https://github.com/Kamforka) in [#490](https://github.com/TheHive-Project/TheHive4py/pull/490)
* [#447](https://github.com/TheHive-Project/TheHive4py/issues/447) - Update `timeline.OutputTimelineEvent`, `timeline.InputCustomEvent` and `timeline.OutputCustomEvent` types by [@Kamforka](https://github.com/Kamforka) in [#488](https://github.com/TheHive-Project/TheHive4py/pull/488)
* [#448](https://github.com/TheHive-Project/TheHive4py/issues/448) - Update `comment.OutputComment` type by [@Kamforka](https://github.com/Kamforka) in [#487](https://github.com/TheHive-Project/TheHive4py/pull/487)

### Other
* [#447](https://github.com/TheHive-Project/TheHive4py/issues/447) - Add docstrings to `timeline` endpoints by [@Kamforka](https://github.com/Kamforka) in [#488](https://github.com/TheHive-Project/TheHive4py/pull/488)
* [#448](https://github.com/TheHive-Project/TheHive4py/issues/448) - Add docstrings to  `comment` endpoints by [@Kamforka](https://github.com/Kamforka) in [#487](https://github.com/TheHive-Project/TheHive4py/pull/487)
* [#491](https://github.com/TheHive-Project/TheHive4py/issues/491) - Add docstrings to `cortex` endpoints by [@Kamforka](https://github.com/Kamforka) in [#492](https://github.com/TheHive-Project/TheHive4py/pull/492)


**Full Changelog**: [2.0.0...2.0.1](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0...2.0.1)

## 2.0.0 (2025-08-04)
### Other
* [#480](https://github.com/TheHive-Project/TheHive4py/issues/480) - Fix deploy_docs dev script by [@Kamforka](https://github.com/Kamforka) in [#481](https://github.com/TheHive-Project/TheHive4py/pull/481)
* [#480](https://github.com/TheHive-Project/TheHive4py/issues/480) - Fix deploy_docs flag typo by [@Kamforka](https://github.com/Kamforka) in [#482](https://github.com/TheHive-Project/TheHive4py/pull/482)
* [#483](https://github.com/TheHive-Project/TheHive4py/issues/483) - Use TheHive v5.5.7 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#484](https://github.com/TheHive-Project/TheHive4py/pull/484)

**Full Changelog**: [2.0.0b13...2.0.0](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b13...2.0.0)

## 2.0.0b13 (2025-07-15)
### Added
* [#441](https://github.com/TheHive-Project/TheHive4py/issues/441) - Add `custom_field.CustomFieldType` type by [@Kamforka](https://github.com/Kamforka) in [#466](https://github.com/TheHive-Project/TheHive4py/pull/466)
* [#444](https://github.com/TheHive-Project/TheHive4py/issues/444) - Add `procedure.get`, `procedure.bulk_create_in_case` and `procedure.bulk_create_in_alert` methods by [@Kamforka](https://github.com/Kamforka) in [#469](https://github.com/TheHive-Project/TheHive4py/pull/469)


### Changed
* [#441](https://github.com/TheHive-Project/TheHive4py/issues/441) - Update `custom_field.InputCustomFieldValue`, `custom_field.InputCustomField` and `custom_field.OutputCustomField` types by [@Kamforka](https://github.com/Kamforka) in [#466](https://github.com/TheHive-Project/TheHive4py/pull/466)
* [#443](https://github.com/TheHive-Project/TheHive4py/issues/443) - Update `observable_type.InputObservableType` and  `observable_type.OutputObservableType` types by [@Kamforka](https://github.com/Kamforka) in [#468](https://github.com/TheHive-Project/TheHive4py/pull/468)
* [#444](https://github.com/TheHive-Project/TheHive4py/issues/444) - Update `procedure.InputProcedure`, `procedure.OutputProcedure` and `procedure.InputUpdateProcedure` types by [@Kamforka](https://github.com/Kamforka) in [#469](https://github.com/TheHive-Project/TheHive4py/pull/469)
* [#445](https://github.com/TheHive-Project/TheHive4py/issues/445) - Update `profile.InputProfile` and `profile.OutputProfile` types by [@Kamforka](https://github.com/Kamforka) in [#470](https://github.com/TheHive-Project/TheHive4py/pull/470)

### Other
* [#441](https://github.com/TheHive-Project/TheHive4py/issues/441) - Add docstrings to `custom_field` endpoints by [@Kamforka](https://github.com/Kamforka) in [#466](https://github.com/TheHive-Project/TheHive4py/pull/466)
* [#443](https://github.com/TheHive-Project/TheHive4py/issues/443) - Add docstrings to `observable_type` endpoints by [@Kamforka](https://github.com/Kamforka) in [#468](https://github.com/TheHive-Project/TheHive4py/pull/468)
* [#444](https://github.com/TheHive-Project/TheHive4py/issues/444) - Add docstrings to `procedure` endpoints by [@Kamforka](https://github.com/Kamforka) in [#469](https://github.com/TheHive-Project/TheHive4py/pull/469)
* [#445](https://github.com/TheHive-Project/TheHive4py/issues/445) - Add docstrings to `profile` endpoints by [@Kamforka](https://github.com/Kamforka) in [#470](https://github.com/TheHive-Project/TheHive4py/pull/470)
* [#446](https://github.com/TheHive-Project/TheHive4py/issues/446) - Add docstrings to `query` endpoints by [@Kamforka](https://github.com/Kamforka) in [#471](https://github.com/TheHive-Project/TheHive4py/pull/471)
* [#467](https://github.com/TheHive-Project/TheHive4py/issues/467) - Introduce `nox` to manage dev scripts by [@Kamforka](https://github.com/Kamforka) in [#472](https://github.com/TheHive-Project/TheHive4py/pull/472)
* [#473](https://github.com/TheHive-Project/TheHive4py/issues/473) - Introduce `ruff` to replace `flake8` and `black` by [@Kamforka](https://github.com/Kamforka) in [#474](https://github.com/TheHive-Project/TheHive4py/pull/474)
* [#477](https://github.com/TheHive-Project/TheHive4py/issues/477) - Use TheHive v5.5.5 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#478](https://github.com/TheHive-Project/TheHive4py/pull/478)

**Full Changelog**: [2.0.0b12...2.0.0b13](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b12...2.0.0b13)

## 2.0.0b12 (2025-06-24)
### Added
* [#436](https://github.com/TheHive-Project/TheHive4py/issues/436) - Add `user.change_password` method by [@Kamforka](https://github.com/Kamforka) in [#454](https://github.com/TheHive-Project/TheHive4py/pull/454)
* [#436](https://github.com/TheHive-Project/TheHive4py/issues/436) - Add `user.InputUserType` and `user.OrganisationLink` types by [@Kamforka](https://github.com/Kamforka) in [#454](https://github.com/TheHive-Project/TheHive4py/pull/454)
* [#437](https://github.com/TheHive-Project/TheHive4py/issues/437) - Implement `task.list_shares`, `task.share` and `task.unshare` methods by [@Kamforka](https://github.com/Kamforka) in [#460](https://github.com/TheHive-Project/TheHive4py/pull/460)
* [#442](https://github.com/TheHive-Project/TheHive4py/issues/442) - Add `attachment.InputAttachment` type by [@Kamforka](https://github.com/Kamforka) in [#456](https://github.com/TheHive-Project/TheHive4py/pull/456) 
* [#440](https://github.com/TheHive-Project/TheHive4py/issues/440) - Add `case_template.link_page_templates` and `case_template.find_page_templates` methods by [@Kamforka](https://github.com/Kamforka)  in [#462](https://github.com/TheHive-Project/TheHive4py/pull/462)
* [#440](https://github.com/TheHive-Project/TheHive4py/issues/440) - Introduce `page_template` endpoints and types by [@Kamforka](https://github.com/Kamforka) in [#462](https://github.com/TheHive-Project/TheHive4py/pull/462)
* [#440](https://github.com/TheHive-Project/TheHive4py/issues/440) - Introduce new project dependency of `typing_extensions` to be able to support the new `Required`/`NotRequired` type annotations by [@Kamforka](https://github.com/Kamforka) in [#462](https://github.com/TheHive-Project/TheHive4py/pull/462)

### Changed
* [#436](https://github.com/TheHive-Project/TheHive4py/issues/436) - Update `user.InputUser`, `user.OutputOrganisationProfile` and `user.InputUpdateUser` types by [@Kamforka](https://github.com/Kamforka) in [#454](https://github.com/TheHive-Project/TheHive4py/pull/454)
* [#442](https://github.com/TheHive-Project/TheHive4py/issues/442) - Update `attachment.OutputAttachment`, `observable.InputObservable` and `observable. InputUpdateObservable` types by [@Kamforka](https://github.com/Kamforka) in [#456](https://github.com/TheHive-Project/TheHive4py/pull/456) 
* [#457](https://github.com/TheHive-Project/TheHive4py/issues/457) - Organize API reference better by [@Kamforka](https://github.com/Kamforka) in [#461](https://github.com/TheHive-Project/TheHive4py/pull/461) 
* [#440](https://github.com/TheHive-Project/TheHive4py/issues/440) - Change `case_template.InputCaseTemplate` and `case_template.OutputCaseTemplate` types by [@Kamforka](https://github.com/Kamforka) in [#462](https://github.com/TheHive-Project/TheHive4py/pull/462)

### Deprecated
* [#436](https://github.com/TheHive-Project/TheHive4py/issues/436) - Deprecate `user.lock` and `user.unlock` methods in favour of `user.update` by [@Kamforka](https://github.com/Kamforka) in [#454](https://github.com/TheHive-Project/TheHive4py/pull/454)

### Other
* [#436](https://github.com/TheHive-Project/TheHive4py/issues/436) - Add docstrings to `user` endpoints by [@Kamforka](https://github.com/Kamforka) in [#454](https://github.com/TheHive-Project/TheHive4py/pull/454)
* [#437](https://github.com/TheHive-Project/TheHive4py/issues/437) - Add docstrings  `task` endpoints by [@Kamforka](https://github.com/Kamforka) in [#460](https://github.com/TheHive-Project/TheHive4py/pull/460)
* [#442](https://github.com/TheHive-Project/TheHive4py/issues/442) - Add docstrings to `observable` endpoints by [@Kamforka](https://github.com/Kamforka) in [#456](https://github.com/TheHive-Project/TheHive4py/pull/456)
* [#458](https://github.com/TheHive-Project/TheHive4py/issues/458) - Use TheHive v5.5.3 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#459](https://github.com/TheHive-Project/TheHive4py/pull/459)
* [#440](https://github.com/TheHive-Project/TheHive4py/issues/440)- Add docstrings to `case_template` endpoints by [@Kamforka](https://github.com/Kamforka) in [#462](https://github.com/TheHive-Project/TheHive4py/pull/462)

**Full Changelog**: [2.0.0b11...2.0.0b12](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b11...2.0.0b12)

## 2.0.0b11 (2025-05-31)
### Added
* [#302](https://github.com/TheHive-Project/TheHive4py/issues/302) - Add `organisation.add_attachment`, `organisation.delete_attachment`, `organisation.download_attachment` and `organisation.find_attachments` methods by [@Kamforka](https://github.com/Kamforka) in [#432](https://github.com/TheHive-Project/TheHive4py/pull/432)
* [#434](https://github.com/TheHive-Project/TheHive4py/issues/434) - Add `alert.import_into_case` and `alert.get_similar_observables` methods by [@Kamforka](https://github.com/Kamforka) in [#439](https://github.com/TheHive-Project/TheHive4py/pull/439)
* [#435](https://github.com/TheHive-Project/TheHive4py/issues/435) - Add `case.change_owner_organisation`, `case.manage_access`, `case.get_similar_observables`, `case.link_case`, `case.delete_case_link`, `case.link_url`, `case.delete_url_link` and `case.get_link_types` methods by [@Kamforka](https://github.com/Kamforka)  in [#450](https://github.com/TheHive-Project/TheHive4py/pull/450)
* [#435](https://github.com/TheHive-Project/TheHive4py/issues/435) - Add `case.OutputCaseObservableMerge`, `case.OutputCaseLink`, `case.OutputImportCase`, `case.InputCaseOwnerOrganisation`, `case.InputCaseAccess`, `case.InputCaseLink` and `case.InputURLLink` types by [@Kamforka](https://github.com/Kamforka)  in [#450](https://github.com/TheHive-Project/TheHive4py/pull/450)
* [#438](https://github.com/TheHive-Project/TheHive4py/issues/438) - Introduce `task_log.add_attachment` method to comply with the naming convention in other endpoints by [@Kamforka](https://github.com/Kamforka) in [#451](https://github.com/TheHive-Project/TheHive4py/pull/451)
### Changed
* [#428](https://github.com/TheHive-Project/TheHive4py/issues/428) - Update `observable.OutputObservableRequired` type by [@3lina](https://github.com/3lina) in [#430](https://github.com/TheHive-Project/TheHive4py/pull/430)
* [#302](https://github.com/TheHive-Project/TheHive4py/issues/302) - Update `organisation.InputBulkOrganisationLink` type by [@Kamforka](https://github.com/Kamforka) in [#432](https://github.com/TheHive-Project/TheHive4py/pull/432)
* [#435](https://github.com/TheHive-Project/TheHive4py/issues/435) - Update `case.InputCase`, `case.OutputCase`, `case.InputUpdateCase` and `custom_field.OutputCustomFieldValue` types by [@Kamforka](https://github.com/Kamforka)  in [#450](https://github.com/TheHive-Project/TheHive4py/pull/450)
* [#438](https://github.com/TheHive-Project/TheHive4py/issues/438) - Update `task_log.create` method to support creation of logs with attachments by [@Kamforka](https://github.com/Kamforka) in [#451](https://github.com/TheHive-Project/TheHive4py/pull/451)
* [#438](https://github.com/TheHive-Project/TheHive4py/issues/438) - Update `task_log.InputTaskLog` and `task_log.OutputTaskLog` types by [@Kamforka](https://github.com/Kamforka) in [#451](https://github.com/TheHive-Project/TheHive4py/pull/451)

### Deprecated
* [#434](https://github.com/TheHive-Project/TheHive4py/issues/434) - Deprecate `alert.download_attachment` method in favour of `organisation.download_attachment` by [@Kamforka](https://github.com/Kamforka) in [#439](https://github.com/TheHive-Project/TheHive4py/pull/439)
* [#435](https://github.com/TheHive-Project/TheHive4py/issues/435) - Deprecate `case.download_attachment` method in favour of `organisation.download_attachment` by [@Kamforka](https://github.com/Kamforka) in [#450](https://github.com/TheHive-Project/TheHive4py/pull/450)
* [#438](https://github.com/TheHive-Project/TheHive4py/issues/438) - Deprecate `task_log.add_attachments` method in favour of `task_log.add_attachment` (note the missing `s` at the end) to comply with the naming convention in other endpoints by [@Kamforka](https://github.com/Kamforka) in [#451](https://github.com/TheHive-Project/TheHive4py/pull/451)

### Other
* [#302](https://github.com/TheHive-Project/TheHive4py/issues/302) - Add docstrings to the `organisation` endpoints by [@Kamforka](https://github.com/Kamforka) in [#432](https://github.com/TheHive-Project/TheHive4py/pull/432)
* [#425](https://github.com/TheHive-Project/TheHive4py/issues/425) - Use TheHive v5.5.2 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#433](https://github.com/TheHive-Project/TheHive4py/pull/433)
* [#438](https://github.com/TheHive-Project/TheHive4py/issues/438) - Add docstrings to the `task_log` endpoints by [@Kamforka](https://github.com/Kamforka) in [#451](https://github.com/TheHive-Project/TheHive4py/pull/451)

### New Contributors
* [@3lina](https://github.com/3lina) made their first contribution in [#430](https://github.com/TheHive-Project/TheHive4py/pull/430)

**Full Changelog**: [2.0.0b10...2.0.0b11](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b10...2.0.0b11)

## 2.0.0b10 (2025-05-13)
### Removed
* [#401](https://github.com/TheHive-Project/TheHive4py/issues/401) - Remove support for python 3.8 by [@Kamforka](https://github.com/Kamforka) in [#407](https://github.com/TheHive-Project/TheHive4py/pull/407)
### Fixed
* [#410](https://github.com/TheHive-Project/TheHive4py/issues/410) - Review and fix alert docs by [@Kamforka](https://github.com/Kamforka) in [#412](https://github.com/TheHive-Project/TheHive4py/pull/412)
* [#417](https://github.com/TheHive-Project/TheHive4py/issues/417) - consider empty dicts in json requests by [@Kamforka](https://github.com/Kamforka) in [#418](https://github.com/TheHive-Project/TheHive4py/pull/418)
### Other
* [#411](https://github.com/TheHive-Project/TheHive4py/issues/411) - Fix changelog linkification script by [@Kamforka](https://github.com/Kamforka) in [#413](https://github.com/TheHive-Project/TheHive4py/pull/413)
* [#408](https://github.com/TheHive-Project/TheHive4py/issues/408) - Use TheHive 5.4.8 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#409](https://github.com/TheHive-Project/TheHive4py/pull/409)
* [#414](https://github.com/TheHive-Project/TheHive4py/issues/414) - Use TheHive v5.4.9 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#415](https://github.com/TheHive-Project/TheHive4py/pull/415)
* [#419](https://github.com/TheHive-Project/TheHive4py/issues/419) - Use TheHive v5.5.1 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#421](https://github.com/TheHive-Project/TheHive4py/pull/421)


**Full Changelog**: [2.0.0b9...2.0.0b10](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b9...2.0.0b10)

## 2.0.0b9 (2025-02-25)
### Added
* [#390](https://github.com/TheHive-Project/TheHive4py/issues/390) - Extend CaseEndpoint with apply_case_template method by [@Kamforka](https://github.com/Kamforka) in [#391](https://github.com/TheHive-Project/TheHive4py/pull/391)
* [#354](https://github.com/TheHive-Project/TheHive4py/issues/354) - Add case endpoint docstrings by [@Kamforka](https://github.com/Kamforka) in [#399](https://github.com/TheHive-Project/TheHive4py/pull/399)
* [#355](https://github.com/TheHive-Project/TheHive4py/issues/355) - Add changelog to docs by [@Kamforka](https://github.com/Kamforka) in [#400](https://github.com/TheHive-Project/TheHive4py/pull/400)
### Removed
* [#398](https://github.com/TheHive-Project/TheHive4py/issues/398) - Remove `update_share` method from case endpoint by [@Kamforka](https://github.com/Kamforka) in [#402](https://github.com/TheHive-Project/TheHive4py/pull/402)
### Fixed
* [#388](https://github.com/TheHive-Project/TheHive4py/issues/388) - Enhance session's error parse method by [@Kamforka](https://github.com/Kamforka) in [#393](https://github.com/TheHive-Project/TheHive4py/pull/393)
* [#389](https://github.com/TheHive-Project/TheHive4py/issues/389) - Fix types.cortex.OutputAnalyzerJob by [@Kamforka](https://github.com/Kamforka) in [#392](https://github.com/TheHive-Project/TheHive4py/pull/392)
* [#395](https://github.com/TheHive-Project/TheHive4py/issues/395) - Fix InputAnalyzerJob type and add regression test by [@JuanTecedor](https://github.com/JuanTecedor) in [#397](https://github.com/TheHive-Project/TheHive4py/pull/397)
### Other
* [#386](https://github.com/TheHive-Project/TheHive4py/issues/386) - Use TheHive 5.4.7 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#387](https://github.com/TheHive-Project/TheHive4py/pull/387)
* [#354](https://github.com/TheHive-Project/TheHive4py/issues/354) - Add case endpoint docs by [@Kamforka](https://github.com/Kamforka) in [#394](https://github.com/TheHive-Project/TheHive4py/pull/394)


**Full Changelog**: [2.0.0b8...2.0.0b9](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b8...2.0.0b9)

## 2.0.0b8 (2025-01-15)

### Added
*  [#376](https://github.com/TheHive-Project/TheHive4py/issues/376) - Add `Has` query filter and fix deprecations, add warning for `Contains` filter by [@JuanTecedor](https://github.com/JuanTecedor) in [#377](https://github.com/TheHive-Project/TheHive4py/pull/377)
*  [#374](https://github.com/TheHive-Project/TheHive4py/issues/374) - Add new endpoint to be able to manage case templates by [@Anko59](https://github.com/Anko59) in [#375](https://github.com/TheHive-Project/TheHive4py/pull/375)

### Changed
*  [#370](https://github.com/TheHive-Project/TheHive4py/issues/370) - Enhance cortex endpoint with additional methods and types by [@Anko59](https://github.com/Anko59) in [#371](https://github.com/TheHive-Project/TheHive4py/pull/371)
*  [#376](https://github.com/TheHive-Project/TheHive4py/issues/376) - Fix outdated query filters to address corresponding TheHive warnings by [@JuanTecedor](https://github.com/JuanTecedor) in [#377](https://github.com/TheHive-Project/TheHive4py/pull/377)
*  [#380](https://github.com/TheHive-Project/TheHive4py/issues/380) - Update case and alert endpoint types by [@Kamforka](https://github.com/Kamforka) in [#383](https://github.com/TheHive-Project/TheHive4py/pull/383)

### Deprecated
*  [#361](https://github.com/TheHive-Project/TheHive4py/issues/361) - Add deprecation warning for python 3.8 by [@Kamforka](https://github.com/Kamforka) in [#384](https://github.com/TheHive-Project/TheHive4py/pull/384)
*  [#376](https://github.com/TheHive-Project/TheHive4py/issues/376) - Deprecate `Contains` query filter in favour of `Has` by [@JuanTecedor](https://github.com/JuanTecedor) in [#377](https://github.com/TheHive-Project/TheHive4py/pull/377)

### Other
*  [#362](https://github.com/TheHive-Project/TheHive4py/issues/362) - Add release.yml to better control auto generated release notes by [@Kamforka](https://github.com/Kamforka) in [#379](https://github.com/TheHive-Project/TheHive4py/pull/379)
*  [#372](https://github.com/TheHive-Project/TheHive4py/issues/372) - Use TheHive 5.4.5 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#373](https://github.com/TheHive-Project/TheHive4py/pull/373)
*  [#381](https://github.com/TheHive-Project/TheHive4py/issues/381) - Use TheHive 5.4.6 in integration tests by [@Kamforka](https://github.com/Kamforka) in [#382](https://github.com/TheHive-Project/TheHive4py/pull/382)

### New Contributors
* [@Anko59](https://github.com/Anko59) made their first contribution in [#371](https://github.com/TheHive-Project/TheHive4py/pull/371)
* [@JuanTecedor](https://github.com/JuanTecedor) made their first contribution in [#377](https://github.com/TheHive-Project/TheHive4py/pull/377)

**Full Changelog**: [2.0.0b7...2.0.0b8](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b7...2.0.0b8)

## 2.0.0b7 (2024-11-24)

### Breaking changes
* `TheHiveApi` client's `verify` argument was improperly set to the default value of `None`, which only raised a warning when the client was connecting to a TheHive instance with an `https://` base url. From now on `verify` will default to `True` that might lead to an SSL verification error, so to fix that one can:
  
    - pass the path to the cert bundle to be used by the client, e.g.: `verify=/path/to/cert/bundle.crt`
    - export the `REQUESTS_CA_BUNDLE` with the cert bundle path, e.g.: `REQUESTS_CA_BUNDLE=/path/to/cert/bundle.crt`
    - disable SSL verification like before - not recommended - e.g.: `verify=None`
 
### Deprecated
* [TheHiveApi.case.update](https://github.com/TheHive-Project/TheHive4py/blob/b3162f695368aefe200740acebd157dfba503e23/thehive4py/endpoints/case.py#L43) method's `case` argument is going to be retired in favor of the `fields` argument to conform with other endpoints update methods.

### Added
*  [#339](https://github.com/TheHive-Project/TheHive4py/issues/339) - add codecov action by [@Kamforka](https://github.com/Kamforka) in [#342](https://github.com/TheHive-Project/TheHive4py/pull/342)
*  [#339](https://github.com/TheHive-Project/TheHive4py/issues/339) - add workflow trigger on merge to main by [@Kamforka](https://github.com/Kamforka) in [#343](https://github.com/TheHive-Project/TheHive4py/pull/343)
*  [#347](https://github.com/TheHive-Project/TheHive4py/issues/347) - Add support for Python 3.13 by [@Kamforka](https://github.com/Kamforka) in [#349](https://github.com/TheHive-Project/TheHive4py/pull/349)
*  [#345](https://github.com/TheHive-Project/TheHive4py/issues/345) - Add initial mkdocs page by [@Kamforka](https://github.com/Kamforka) in [#346](https://github.com/TheHive-Project/TheHive4py/pull/346)
*  [#301](https://github.com/TheHive-Project/TheHive4py/issues/301) - Add client, alert and api reference docs by [@Kamforka](https://github.com/Kamforka) in [#350](https://github.com/TheHive-Project/TheHive4py/pull/350)
*  [#340](https://github.com/TheHive-Project/TheHive4py/issues/340) - Add retry mechanism by [@Kamforka](https://github.com/Kamforka) in [#344](https://github.com/TheHive-Project/TheHive4py/pull/344)
 
### Changed 
* Patch important note sections in README by [@Kamforka](https://github.com/Kamforka) in [#337](https://github.com/TheHive-Project/TheHive4py/pull/337)
* Bump actions/download-artifact from 3 to 4.1.7 in /.github/workflows by [@dependabot](https://github.com/dependabot) in [#338](https://github.com/TheHive-Project/TheHive4py/pull/338)
*  [#301](https://github.com/TheHive-Project/TheHive4py/issues/301) - Adjust thehive4py title's font size by [@Kamforka](https://github.com/Kamforka) in [#357](https://github.com/TheHive-Project/TheHive4py/pull/357)
*  [#359](https://github.com/TheHive-Project/TheHive4py/issues/359) - Upgrade test integrator to use v5.4.2 by [@Kamforka](https://github.com/Kamforka) in [#360](https://github.com/TheHive-Project/TheHive4py/pull/360)

### New Contributors
* [@dependabot](https://github.com/dependabot) made their first contribution in [#338](https://github.com/TheHive-Project/TheHive4py/pull/338)

**Full Changelog**: [2.0.0b6...2.0.0b7](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b6...2.0.0b7)

## 2.0.0b6 (2024-08-28)

### What's Changed
* Review task type hints by [@Kamforka](https://github.com/Kamforka) in [#318](https://github.com/TheHive-Project/TheHive4py/pull/318)
* Extend alert endpoint with attachment methods by [@Kamforka](https://github.com/Kamforka) in [#321](https://github.com/TheHive-Project/TheHive4py/pull/321)
* Rework test container by [@Kamforka](https://github.com/Kamforka) in [#326](https://github.com/TheHive-Project/TheHive4py/pull/326)
* Align pyproject.toml to Git Repo License of MIT by [@jamesmckibbenathrb](https://github.com/jamesmckibbenathrb) in [#330](https://github.com/TheHive-Project/TheHive4py/pull/330)
* Update TheHive icon link in README.md by [@Kamforka](https://github.com/Kamforka) in [#331](https://github.com/TheHive-Project/TheHive4py/pull/331)
* Add a generic query endpoint and align case update fields with other update methods by [@Kamforka](https://github.com/Kamforka) in [#334](https://github.com/TheHive-Project/TheHive4py/pull/334)

### New Contributors
* [@jamesmckibbenathrb](https://github.com/jamesmckibbenathrb) made their first contribution in [#330](https://github.com/TheHive-Project/TheHive4py/pull/330)

**Full Changelog**: [2.0.0b5...2.0.0b6](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b5...2.0.0b6)


## 2.0.0b5 (2023-10-13)

### What's Changed
Merged Pull Requests
* Delete unused setup.py by [@Kamforka](https://github.com/Kamforka) in [#298](https://github.com/TheHive-Project/TheHive4py/pull/298)
* Actualize main with develop by [@Kamforka](https://github.com/Kamforka) in [#297](https://github.com/TheHive-Project/TheHive4py/pull/297)
* Enhance readme by [@Kamforka](https://github.com/Kamforka) in [#299](https://github.com/TheHive-Project/TheHive4py/pull/299)
* Add deployment workflow by [@Kamforka](https://github.com/Kamforka) in [#300](https://github.com/TheHive-Project/TheHive4py/pull/300)
* Update important note and add query examples by [@Kamforka](https://github.com/Kamforka) in [#305](https://github.com/TheHive-Project/TheHive4py/pull/305)
* Change to MIT license by [@Kamforka](https://github.com/Kamforka) in [#306](https://github.com/TheHive-Project/TheHive4py/pull/306)
* Get rid of setup.cfg by [@Kamforka](https://github.com/Kamforka) in [#309](https://github.com/TheHive-Project/TheHive4py/pull/309)
* Fix and update filters by [@Kamforka](https://github.com/Kamforka) in [#310](https://github.com/TheHive-Project/TheHive4py/pull/310)
* Bump thehive4py-integrator to v5.2.5 by [@Kamforka](https://github.com/Kamforka) in [#312](https://github.com/TheHive-Project/TheHive4py/pull/312)


**Full Changelog**: [2.0.0b4...2.0.0b5](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b4...2.0.0b5)

## 2.0.0b4 (2023-01-20)

### What's Changed
[Full Changelog](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b3...2.0.0b4)

**Closed issues:**

- Add case and alert TTPs operations [\#268](https://github.com/TheHive-Project/TheHive4py/issues/268)
- How to perform a bulk-insert of observables [\#263](https://github.com/TheHive-Project/TheHive4py/issues/263)

**Merged pull requests:**

- add py.typed to the project to please mypy and make the library PEP-561 compliant [\#272](https://github.com/TheHive-Project/TheHive4py/pull/272) ([Kamforka](https://github.com/Kamforka))
- 268 add case and alert ttps operations [\#271](https://github.com/TheHive-Project/TheHive4py/pull/271) ([Kamforka](https://github.com/Kamforka))
- Test observable attachment download [\#270](https://github.com/TheHive-Project/TheHive4py/pull/270) ([Kamforka](https://github.com/Kamforka))
- Add parameters to method alert.promote\_to\_case\(\) [\#269](https://github.com/TheHive-Project/TheHive4py/pull/269) ([vdebergue](https://github.com/vdebergue))
- Update README.md [\#267](https://github.com/TheHive-Project/TheHive4py/pull/267) ([ater49](https://github.com/ater49))
- Download an attachment from an observable [\#266](https://github.com/TheHive-Project/TheHive4py/pull/266) ([mike1796](https://github.com/mike1796))
- Create local ci commands for devs [\#265](https://github.com/TheHive-Project/TheHive4py/pull/265) ([Kamforka](https://github.com/Kamforka))
- Add observableType endpoints [\#264](https://github.com/TheHive-Project/TheHive4py/pull/264) ([Black-Pearl25](https://github.com/Black-Pearl25))
- Migrate to pyproject.toml [\#262](https://github.com/TheHive-Project/TheHive4py/pull/262) ([Kamforka](https://github.com/Kamforka))
- Add basic ci workflow [\#261](https://github.com/TheHive-Project/TheHive4py/pull/261) ([Kamforka](https://github.com/Kamforka))


## 2.0.0b3 (2022-10-24)

### What's Changed
[Full Changelog](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b2...2.0.0b3)

**Closed issues:**

- Use between with 2 dates [\#257](https://github.com/TheHive-Project/TheHive4py/issues/257)
- JSONDecodeError not caught correctly when using AWS Lambda [\#255](https://github.com/TheHive-Project/TheHive4py/issues/255)
- thehive4py==1.8.1 Code Erroe [\#254](https://github.com/TheHive-Project/TheHive4py/issues/254)

**Merged pull requests:**

- Set InputAlert's date property as optional [\#260](https://github.com/TheHive-Project/TheHive4py/pull/260) ([Kamforka](https://github.com/Kamforka))
- Use json.loads instead of relying on requests' json method [\#259](https://github.com/TheHive-Project/TheHive4py/pull/259) ([Kamforka](https://github.com/Kamforka))
- Persist error response data in TheHiveError [\#258](https://github.com/TheHive-Project/TheHive4py/pull/258) ([Kamforka](https://github.com/Kamforka))

## 2.0.0b2 (2022-08-20)

### What's Changed
*  [#250](https://github.com/TheHive-Project/TheHive4py/issues/250) - Implement list comment methods for alerts and cases by [@Kamforka](https://github.com/Kamforka) in [#251](https://github.com/TheHive-Project/TheHive4py/pull/251)
* [fr] ability to manage multi valued customfields by [@Kamforka](https://github.com/Kamforka) in [#253](https://github.com/TheHive-Project/TheHive4py/pull/253)


**Full Changelog**: [2.0.0b1..2.0.0b2](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b1..2.0.0b2)


## 2.0.0b1 (2022-08-05)

### What's Changed
*  [#250](https://github.com/TheHive-Project/TheHive4py/issues/250) - Implement list comment methods for alerts and cases by [@Kamforka](https://github.com/Kamforka) in [#251](https://github.com/TheHive-Project/TheHive4py/pull/251)


**Full Changelog**: [2.0.0b0...2.0.0b1](https://github.com/TheHive-Project/TheHive4py/compare/2.0.0b0...2.0.0b1)

## 2.0.0b0 (2022-08-05)

### What's Changed
* Update for 5.0.1 by [@vdebergue](https://github.com/vdebergue) in [#241](https://github.com/TheHive-Project/TheHive4py/pull/241)
* added case.set_share by [@migueldo](https://github.com/migueldo) in [#242](https://github.com/TheHive-Project/TheHive4py/pull/242)

### New Contributors
* [@vdebergue](https://github.com/vdebergue) made their first contribution in [#241](https://github.com/TheHive-Project/TheHive4py/pull/241)
* [@migueldo](https://github.com/migueldo) made their first contribution in [#242](https://github.com/TheHive-Project/TheHive4py/pull/242)

**Full Changelog**: [2.0.0b0](https://github.com/TheHive-Project/TheHive4py/commits/2.0.0b0)