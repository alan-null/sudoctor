# Changelog

All notable changes to sudoctor are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

Add entries under **Unreleased** as changes land. When releasing, rename that section to the new version and date. Each release's section becomes its GitHub release notes.

## [Unreleased]

## [0.2.0] - 2026-12-14

### Added

- System health checks for uptime, 15-minute load per CPU, available memory, and swap, with thresholds you can override per host through `sudoctor_system`, and a System health module in the dashboard. Swap warns only while available memory is also low.
- This changelog. GitHub release notes now come from its entries, and the dashboard's About page and footer link to it.

### Changed

- The dashboard Overview is now an at-a-glance view: hosts counted by status, and one tile per host with its main finding and disk and memory use, hosts needing attention first. Full reports moved to a separate Hosts page.
- Critical checks now count as report issues, so available memory below the critical threshold fails `check`.

## [0.1.0] - 2026-11-18

First versioned release.

### Added

- Ansible playbooks to set up hosts, check health, run serial updates with optional reboots, recover, and store reports, all driven from your PC over SSH.
- Health collector for disk, memory, load, services, application health, OS and kernel details, APT updates, security-suite updates, reboot requirements, and OS lifecycle dates.
- Security checks for SSH password authentication and root login, firewall rules on nftables and iptables, TCP listeners against an allowlist, and certificate expiry.
- Restricted sudo rule that lets the SSH account run only the health collector without a password, and optional dedicated check accounts created with `sudoctor-check-user`.
- Docker Compose deployment with a scheduler that runs checks on a cron schedule and a separate, minimal dashboard image, published to GHCR for `linux/amd64` and `linux/arm64`.
- Dashboard with a hosts overview, per-host snapshot history, interactive resource charts, a demo mode, and a demo site on GitHub Pages.
- Notifications from scheduled checks to ntfy, Discord, Slack, webhooks, or custom plugins, configured with rules and providers, with a preview command and a dashboard page for open alerts and recent deliveries.
- Version shown in the dashboard footer, with a notice when a newer release exists or the dashboard and scheduler versions differ. Set `SUDOCTOR_UPDATE_CHECK=false` to turn off the release check.

[Unreleased]: https://github.com/alan-null/sudoctor/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/alan-null/sudoctor/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/alan-null/sudoctor/releases/tag/v0.1.0
