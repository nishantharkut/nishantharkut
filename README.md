<div align="center">
  <h1>Nishant Harkut</h1>
  <p>Backend-Focused Software Engineer · Applied AI/ML & Security </p>
  <p>
    <a href="https://www.nishantharkut.tech/">Portfolio</a>
    &nbsp;&middot;&nbsp;
    <a href="https://www.linkedin.com/in/nishant-harkut/">LinkedIn</a>
    &nbsp;&middot;&nbsp;
    <a href="mailto:nhnishantharkut@gmail.com">Email</a>
  </p>
</div>

> **Note:** This is my main account for software engineering and open-source work. Research code is at [@nishantharkut-research](https://github.com/nishantharkut-research).

I work across the full stack. Most of my work uses React and TypeScript for the interface, with Python, FastAPI, PostgreSQL, and AWS behind it.

I am an Information Technology student at IIIT Gwalior (graduating 2028). In Oct–Dec 2026 I was a full-stack developer intern. At [QuickIntell](https://quickintell.com/), I worked as a Software Engineering Intern on production healthcare RCM software, automated testing, debugging, and release QA. At [Cook N Klean](https://www.cooknklean.com/), I worked as a Product Design Engineering Intern, creating product screens and reusable Figma components.

## Open source

**23 merged upstream pull requests across seven repositories in 2026.** I also investigate bugs, write reproducible reports, and review changes by other contributors.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/research/oss-merges-dark.svg">
  <img src="./assets/research/oss-merges-light.svg" width="640" alt="Timeline of 23 merged pull requests in 2026: Mifos React 4, Mifos Angular 1, JoinMarket NG 1, ESP Website 9, openZIM mwoffliner 5, Talawa Admin 2, erddapy 1.">
</picture>
</p>

### Selected work

| Project | What was wrong | What I changed | Pull request |
|---|---|---|---|
| **JoinMarket NG** | The CoinJoin and tumbler takers ignored the daemon's configured data directory. | Passed the daemon's data directory into both builders and added regression tests. | [#694](https://github.com/joinmarket-ng/joinmarket-ng/pull/694) |
| **Mifos Angular** | Changing a user's office retained stale staff selections and could apply a late response from the previous office. | Cleared staff on office change, cancelled stale requests and covered both Create and Edit User. | [#4434](https://github.com/openMF/web-app/pull/4434) |
| **Mifos React** | Saving Edit User dropped the user's roles and staff. I filed it as MXWAR-366. | Roles and staff are kept on save. 5 files, +363/-31. Approved and merged by a maintainer. | [#327](https://github.com/openMF/mifos-x-web-app-react/pull/327) |
| **Mifos React** | Fixed and recurring deposit product pages did not show the deposit amount. | The amount is shown. 5 files, +256/-6. | [#313](https://github.com/openMF/mifos-x-web-app-react/pull/313) |
| **ESP Website** | Module management forms had no CSRF token. | Added the token to the forms. +92. | [#4691](https://github.com/learning-unlimited/ESP-Website/pull/4691) |
| **ESP Website** | Module management drag and drop could not be used from the keyboard (WCAG 2.1.1). | Made it keyboard-accessible. +142/-8. | [#4715](https://github.com/learning-unlimited/ESP-Website/pull/4715) |
| **ESP Website** | The autoscheduler's swap check called a method that does not exist, so swap constraints were silently bypassed ([#5057](https://github.com/learning-unlimited/ESP-Website/issues/5057)). | Fixed the call. +113/-1. | [#5085](https://github.com/learning-unlimited/ESP-Website/pull/5085) |
| **openZIM mwoffliner** | Images using inline `data:` URLs were broken ([#2670](https://github.com/openzim/mwoffliner/issues/2670)). | Inline `data:` URL images are preserved. 3 files, +25/-1. | [#2672](https://github.com/openzim/mwoffliner/pull/2672) |

I report issues before fixing them when appropriate, including [ESP Website](https://github.com/learning-unlimited/ESP-Website/issues?q=is%3Aissue+author%3Anishantharkut), [JoinMarket NG](https://github.com/joinmarket-ng/joinmarket-ng/issues?q=is%3Aissue+author%3Anishantharkut) and [eventyay](https://github.com/fossasia/eventyay/issues?q=is%3Aissue+author%3Anishantharkut).

<details>
<summary>All 23 merged upstream pull requests</summary>

| Project | Pull request | Merged | Title |
|---|---|---|---|
| JoinMarket NG | [#694](https://github.com/joinmarket-ng/joinmarket-ng/pull/694) | 2026-12-27 | fix(jmwalletd): use --data-dir for CoinJoin and tumbler takers |
| Mifos React | [#355](https://github.com/openMF/mifos-x-web-app-react/pull/355) | 2026-12-20 | MXWAR-389: Let Edit User change the username, password expiry and staff link |
| Mifos React | [#354](https://github.com/openMF/mifos-x-web-app-react/pull/354) | 2026-12-19 | MXWAR-388: Allow several roles and no staff on Create User |
| Mifos Angular | [#4434](https://github.com/openMF/web-app/pull/4434) | 2026-12-11 | WEB-1575: Clear the staff when the office changes on Create and Edit User |
| Mifos React | [#327](https://github.com/openMF/mifos-x-web-app-react/pull/327) | 2026-12-04 | MXWAR-366: Keep the user's roles and staff when saving Edit User |
| Mifos React | [#313](https://github.com/openMF/mifos-x-web-app-react/pull/313) | 2026-11-30 | MXWAR-292: Show the deposit amount on fixed and recurring deposit product details |
| ESP Website | [#5085](https://github.com/learning-unlimited/ESP-Website/pull/5085) | 2026-08-14 | autoscheduler: fix swap constraint delegation typo (#5057) |
| ESP Website | [#4691](https://github.com/learning-unlimited/ESP-Website/pull/4691) | 2026-05-16 | Bug/Security Fix : add {% csrf_token %} to module management forms |
| ESP Website | [#4715](https://github.com/learning-unlimited/ESP-Website/pull/4715) | 2026-04-01 | Fix: make module management keyboard-accessible (WCAG 2.1.1) |
| ESP Website | [#5093](https://github.com/learning-unlimited/ESP-Website/pull/5093) | 2026-03-15 | media: normalize tracked filename case (#5092) |
| ESP Website | [#4610](https://github.com/learning-unlimited/ESP-Website/pull/4610) | 2026-03-02 | Remove @python_2_unicode_compatible from program app (part 2 of 3) |
| ESP Website | [#4605](https://github.com/learning-unlimited/ESP-Website/pull/4605) | 2026-03-02 | Remove @python_2_unicode_compatible from misc apps (part 1 of 3) |
| ESP Website | [#4611](https://github.com/learning-unlimited/ESP-Website/pull/4611) | 2026-03-02 | Remove @python_2_unicode_compatible from users app (part 3 of 3) |
| ESP Website | [#4511](https://github.com/learning-unlimited/ESP-Website/pull/4511) | 2026-03-02 | Set DEFAULT_AUTO_FIELD to silence Django 3.2+ models.W042 warnings |
| ESP Website | [#4508](https://github.com/learning-unlimited/ESP-Website/pull/4508) | 2026-03-02 | Replace deprecated unittest assertion aliases with modern equivalents |
| openZIM mwoffliner | [#2668](https://github.com/openzim/mwoffliner/pull/2668) | 2026-03-27 | Remove unused mocha from production dependencies |
| openZIM mwoffliner | [#2669](https://github.com/openzim/mwoffliner/pull/2669) | 2026-03-27 | replace loose equality with strict equality |
| openZIM mwoffliner | [#2672](https://github.com/openzim/mwoffliner/pull/2672) | 2026-03-25 | Fix #2670 by preserving inline data: URL images |
| openZIM mwoffliner | [#2661](https://github.com/openzim/mwoffliner/pull/2661) | 2026-03-19 | Bug : Remove unused Redis deps from test files |
| openZIM mwoffliner | [#2662](https://github.com/openzim/mwoffliner/pull/2662) | 2026-03-19 | bug : use logger.error instead of console.log |
| Talawa Admin | [#6418](https://github.com/PalisadoesFoundation/talawa-admin/pull/6418) | 2026-01-15 | refactor(ActionItemModal): extract AssignmentTypeSelector component [Part 2/5] |
| Talawa Admin | [#6314](https://github.com/PalisadoesFoundation/talawa-admin/pull/6314) | 2026-01-11 | refactor(ActionItemModal): extract ApplyToSelector component [Part 1/5] |
| erddapy | [#442](https://github.com/ioos/erddapy/pull/442) | 2026-03-18 | Fix typo in the xarray_erddap |

</details>

### Investigations and technical reviews

- **OpenSSF BEAR:** [Dependency-risk pilot](https://github.com/ossf/wg-bear/issues/118) across npm, PyPI and Cargo, with reproducible datasets, independent replication and follow-up review of package-to-repository mappings and bundled dependency identity. [SBOM validation](https://github.com/ossf/wg-bear/issues/115) compared names and versions in 698 dependency entries across 24 npm/PyPI roots.
- **BOMHort:** [Version coverage study](https://github.com/seebom-labs/BOMHort/issues/509#issuecomment-7810227120) using 220 CNCF project SBOMs, and [end-of-life signal analysis](https://github.com/seebom-labs/BOMHort/issues/510#issuecomment-7810228000).
- **Mifos Copilot:** [Review of audit-log persistence](https://github.com/openMF/mcp-mifosx/pull/761) using a local Fineract instance. Identified a serialized-size mismatch, naming validation differences and stale office caching; the PR author confirmed and addressed the findings.
- **Shopstr:** [Wallet state race](https://github.com/shopstr-eng/shopstr/pull/1117) reproduced and addressed in an open PR; another contributor independently tested the change against multiple payment and receive scenarios.

## Security and research

**[TinyRF-KD](https://github.com/nishantharkut-research/TinyRF-KD)**, under review at IEEE Transactions on Instrumentation and Measurement. How much of a random-forest intrusion detector survives when it is shrunk into small neural networks that run on a microcontroller? I checked more than accuracy: probability scores, agreement with the forest, and what happens after conversion to integer arithmetic. The code, ten-seed results and a reproducibility guide are public, including the runs that failed.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/research/tinyrf-gates-dark.svg">
  <img src="./assets/research/tinyrf-gates-light.svg" width="640" alt="40 compressed models: 26 pass the integer-conversion check and match the Python reference exactly; 14 fail and stay in the repository.">
</picture>
</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/research/tinyrf-brier-dark.svg">
  <img src="./assets/research/tinyrf-brier-light.svg" width="640" alt="Brier score for two student networks over ten seeds: the model distilled from the forest scores lower than the same network trained from labels alone in every seed.">
</picture>
</p>

Also in the research account:

- **[TinyML IDS Telemetry](https://github.com/nishantharkut-research/TinyML-IDS-Telemetry) and [MeterTrace](https://github.com/nishantharkut-research/IoT-Energy-Data-Pipeline):** Kafka and Spark pipelines whose results are checked against separate Hadoop code, with duplicated, late and malformed input.
- **[Covid-RARS](https://github.com/nishantharkut-research/Covid-RARS):** a smaller study. Six cough-only COVID classifiers that score 0.74 to 0.87 AUROC on one dataset score 0.48 to 0.55 on another.

## Selected Projects

**[Zervelith](https://github.com/nishantharkut/zervelith)** &middot; [Demo](https://nishantharkut.github.io/zervelith/) &middot; [Releases](https://github.com/nishantharkut/zervelith/releases)<br>
Native Rust and Slint Linux display and hardware control center, with Wayland/X11 display backends, DDC/CI monitor calibration, power profiles and hardware-aware thermal controls. Provides packaged Linux releases and documents hardware-specific limitations.

<table>
  <tr>
    <td width="50%">
      <a href="https://github.com/nishantharkut/PocketBuddy">
        <img src="./assets/projects/pocketbuddy.png" alt="PocketBuddy interface">
      </a>
    </td>
    <td width="50%">
      <a href="https://github.com/Codealpha07/GitLore">
        <img src="./assets/projects/gitlore.png" alt="GitLore interface">
      </a>
    </td>
  </tr>
</table>

**[PocketBuddy](https://github.com/nishantharkut/PocketBuddy)** &middot; [Live](https://d3g6cg7q9hn7hi.cloudfront.net/) &middot; Amazon HackOn 6.0 Grand Finalist<br>
Student finance platform with HMAC-signed AWS ingestion, SQS/DLQ recovery, DynamoDB idempotency, and 166 Python tests.

**[GitLore](https://github.com/Codealpha07/GitLore)** &middot; [Live](https://gitlore-weld.vercel.app/) &middot; HackByte 4.0 finalist<br>
Searchable engineering decisions from pull requests and reviews, with 35+ Hono endpoints, signed GitHub webhooks, cited answers, and approval before draft pull requests.

## Tools

<table>
  <tr>
    <td width="22%"><strong>Languages</strong></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/filled-languages-dark.svg">
        <img src="./assets/icons/filled-languages-light.svg" height="30" alt="Python, TypeScript, JavaScript, and C++">
      </picture><br>
      <sub>Python &middot; TypeScript &middot; JavaScript &middot; Rust &middot; C and C++</sub>
    </td>
  </tr>
  <tr>
    <td><strong>Web and APIs</strong></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/filled-web-dark.svg">
        <img src="./assets/icons/filled-web-light.svg" height="30" alt="React, Next.js, Node.js, Express, Hono, FastAPI, and Django">
      </picture><br>
      <sub>React &middot; Next.js &middot; Node.js &middot; Express &middot; Hono &middot; FastAPI &middot; Django</sub>
    </td>
  </tr>
  <tr>
    <td><strong>Data and infrastructure</strong></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/filled-data-dark.svg">
        <img src="./assets/icons/filled-data-light.svg" height="30" alt="PostgreSQL, MySQL, MongoDB, AWS, Docker, and Linux">
      </picture><br>
      <sub>PostgreSQL &middot; MySQL &middot; MongoDB &middot; AWS &middot; Docker &middot; Linux</sub>
    </td>
  </tr>
  <tr>
    <td><strong>Workflow</strong></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/icons/filled-workflow-dark.svg">
        <img src="./assets/icons/filled-workflow-light.svg" height="30" alt="Git, GitHub, Postman, Figma, Claude, and Cursor">
      </picture><br>
      <sub>Git &middot; GitHub &middot; Postman &middot; Figma &middot; Claude Code &middot; Codex &middot; Cursor</sub>
    </td>
  </tr>
</table>

## Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile/contributions-dark.svg">
  <img src="./profile/contributions-light.svg" width="100%" alt="Nishant Harkut's GitHub contributions over the past year">
</picture>
