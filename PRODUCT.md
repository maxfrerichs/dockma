# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Mac developers on Apple Silicon who run Docker Desktop, OrbStack or Colima now. They come to dockma.dev to find out what dockma does differently. If it is good for them, they install it from the same page. Most of them know Docker well. Many do not know Virtualization.framework, vsock or virtiofs.

Secondary: people who want to read and rebuild a small Linux guest. The guest internals are further down the page for them.

## Product Purpose

dockma runs Docker Engine in a minimal Linux VM on Apple's Virtualization.framework. The `docker` CLI on the Mac talks to the engine through a Unix socket, and a launchd job keeps the VM running in the background. The site succeeds when an evaluating developer understands the difference in one screen and runs the install command.

## Positioning

- The guest exists only to run Docker. A custom 6.18 LTS kernel, configured from `tinyconfig`, with no modules, and a busybox initramfs with Docker's static binaries. One Dockerfile builds all of it (`make guest`).
- It uses Apple's own Virtualization.framework directly: a Swift daemon (`dockmad`) owns the VM, and a Go agent in the guest serves vsock.
- Free, MIT licensed, no account.
- Honest about its state: early development, Apple Silicon only, tested on macOS 27. For a production-ready tool, the site recommends Colima.

## Operating Context

The visitor reads the page on a Mac, often next to a terminal. They compare it with the tool they use now. They copy the install command, then `dockma start` and `docker context use dockma`.

## Capabilities and Constraints

- Requirements: Apple Silicon, macOS 14 or later (only macOS 27 is tested), the `docker` CLI (`brew install docker`). Rosetta is optional, for amd64 images.
- Features (README and CHANGELOG are the source): `$HOME` shared at the same path through virtiofs; published ports on `localhost` (IPv4, IPv6, UDP, ports below 1024); `host.docker.internal` and `host-gateway`; amd64 images through Rosetta for Linux; `dockma shell`, which works when dockerd does not; `~/.dockma/daemon.json` merged over dockerd's config, with registry mirrors, proxies and CA certificates; `/dev/net/tun`, kind, k3s and Docker-in-Docker; a sparse data disk, trimmed hourly; a restart after a guest crash and a reboot 5 s after a kernel panic; an install script checked against `SHA256SUMS`.
- Limitations (README "Limitations"): only the home directory is shared; a path outside it mounts as an empty directory. SCTP is not forwarded. The guest root filesystem uses about 163 MB of RAM. Nothing reclaims guest memory yet.
- The homepage text is in `site/content/_index.md`. Versions come from `vm/Dockerfile` through placeholders; do not write them as literals.

## Brand Commitments

- The name is "dockma", always lower case.
- Do not use the Docker logo or any Apple mark (the Apple logo, Apple product icons). Keep the trademark disclaimer in the footer.
- Voice: plain, exact and technical. Simplified Technical English (ASD-STE100). No slogans, no hype words ("seamless", "just works", "blazing").

## Evidence on Hand

Measured numbers that may be published. Show each with the version it was measured on:

| Number | Version | Source |
|---|---|---|
| Docker ready about 1.0 s after boot starts (median 1050 ms, 5 runs) | 0.6.0 | `scripts/bench.sh`, `params.bootSeconds` in `site/hugo.toml` |
| `docker run` of a container that exits at once: about 80 ms (was 170 ms) | 0.6.0 | CHANGELOG |
| Sequential write to the container filesystem: 5.3 GB/s for 1 GiB (was 4.1) | 0.6.0 | CHANGELOG |

Other real material: the `dockma status` output, the architecture (docs/architecture.md), the command reference generated from the CLI.

Absent, do not invent: testimonials, user or download counts, company logos, comparisons with Docker Desktop, OrbStack or Lima (the raw data is gone, the sample was small and OrbStack's licence terms are not checked), prices.

## Product Principles

1. Show the mechanism, not adjectives. A command and its output beat a claim.
2. Say what does not work as clearly as what works.
3. Every number has a version and a method.
4. The visitor can install in one copy, and can read the script first.
