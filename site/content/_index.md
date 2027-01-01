---
# The homepage. Its text lives here; layouts/index.html only arranges it.
# Placeholders, filled in at build time:
#   {kernel} {kernelSeries} {docker}  versions pinned in vm/Dockerfile
#   {boot}                            params.bootSeconds in hugo.toml
#   {installURL}                      this site's install.sh
#   {repo}                            the GitHub repository's URL
# The text before the first "## " goes into the hero, under the tagline.
# Each "## Heading {#id}" starts a section. A ```sh block gets a copy button
# that skips "#" comments; ```sh {label="Copy …"} names it for screen readers;
# ```sh {.install} is the one-line install command;
# a ```console block is output, with "$ " marking the command.
# A {.class} line under a paragraph, list or table sets its CSS class.
tagline: "Docker Engine in a small Linux VM, on Apple's own Virtualization.framework. Your `docker` CLI stays on the Mac."
# The parts of FIG. 1, numbered from the bottom of the drawing up.
# label is the text beside the part in the drawing; the rest is the parts list.
parts:
  - label: "Your Mac"
    name: "Your Mac, Apple Silicon, macOS 14 or later"
  - label: "dockmad"
    name: "dockmad, a launchd job that owns the VM"
    value: "Swift"
  - label: "vsock"
    name: "vsock: the Docker socket, `dockma shell` and ports"
  - label: "dockma-agent"
    name: "dockma-agent, the service in the guest"
    value: "Go"
  - label: "Linux {kernel}"
    name: "Linux kernel from tinyconfig, no modules"
    value: "{kernel}"
  - label: "dockerd · docker-proxy · sh"
    name: "Docker Engine, static binaries on busybox"
    value: "{docker}"
# major: true prints the entry large, in the first row; keep the most important first.
features:
  - title: "Your files, at the same path"
    major: true
    body: '`docker run -v "$PWD:/src"` works in any folder under your home directory, which virtiofs shares at the same path.'
  - title: "Ports on localhost"
    major: true
    body: "`-p 8080:80` answers on `localhost:8080`, IPv4 and IPv6, UDP and ports below 1024 included."
  - title: "Ready in about {boot} s"
    major: true
    body: "Docker answers about {boot} s after the VM starts. The kernel has only what Docker needs."
  - title: "amd64 images"
    major: true
    body: "`--platform linux/amd64` runs x86-64 images through Rosetta for Linux."
  - title: "Containers reach the Mac"
    body: "`host.docker.internal` and `host-gateway` resolve to your Mac."
  - title: "A shell in the VM"
    body: "`dockma shell`, also when dockerd does not answer."
  - title: "Your dockerd settings"
    body: "`~/.dockma/daemon.json`: registry mirrors, proxies, CA certificates."
  - title: "VPNs, kind and k3s"
    body: "`/dev/net/tun` and the kernel options that kind, k3s and Docker-in-Docker need."
  - title: "A disk that gives space back"
    body: "Sparse and trimmed every hour. `dockma config --disk` makes it larger."
  - title: "Restarts after a crash"
    body: "launchd restarts the VM, and a guest that panics reboots in 5 s."
---

```sh {.install}
curl -fsSL {installURL} | sh
```

Installs the latest release to `~/.local/bin` and checks it against the release's `SHA256SUMS`. [Read the script]({repo}/blob/main/install.sh) before you run it.
{.install-note}

## What changes on your Mac {#features}

You keep the `docker` CLI and your workflow. dockma replaces the engine behind it, as Docker Desktop, Colima or OrbStack do.

{{< features >}}

## Measured {#measured}

| Measurement | Result | Version | Source |
|---|---|---|---|
| VM boot until Docker answers | about {boot} s | 0.6.0 | median of 5 runs, [`scripts/bench.sh`]({repo}/blob/main/scripts/bench.sh) |
| `docker run` of a container that exits at once | about 80 ms (was 170 ms) | 0.6.0 | [release notes]({repo}/blob/main/CHANGELOG.md) |
| Sequential write of 1 GiB in a container | 5.3 GB/s (was 4.1 GB/s) | 0.6.0 | [release notes]({repo}/blob/main/CHANGELOG.md) |
{.measured caption="Measured results, each with the dockma version it was measured on and its source"}

All results come from one Mac. There is no comparison with other engines yet.
{.note}

## The guest {#vm}

The daemon, `dockmad`, owns the VM and sends the Docker, shell and port connections over vsock to a Go agent in the guest (FIG. 1). The guest is not a general-purpose distribution. Everything in it exists to run Docker, and one Dockerfile builds all of it.

- **Kernel:** Linux {kernel}, configured from `tinyconfig` with only what Docker needs. Everything is built in, with no modules.
- **Userspace:** a busybox initramfs with Docker {docker}'s static binaries. Its init keeps two services running: `dockma-agent` on vsock, and `dockerd`.
- **Stateless root:** the root filesystem is new on every boot. Only `/var/lib/docker` is on the data disk.
- **Verifiable:** kernel and Docker downloads are pinned and sha256-checked. Release builds carry provenance attestations. dockma is MIT licensed.
{.facts}

[Full architecture]({repo}/blob/main/README.md#how-it-works)

## Quick start {#quick-start}

### Install a release {.sub}

```sh {label="Copy the install and start commands"}
# 1. Install the dockma CLI and its Linux guest from the latest release
curl -fsSL {installURL} | sh

# 2. Start the VM and point the docker CLI at it
dockma start
docker context use dockma
docker run --rm hello-world
```

You need an Apple Silicon Mac with macOS 14 or later and the `docker` CLI (`brew install docker`). The [script]({repo}/blob/main/install.sh) checks the download against the release's `SHA256SUMS` (and its build attestation, if `gh` is logged in), installs `dockma` to `~/.local/bin` and fetches the matching Linux guest. Set `DOCKMA_VERSION` to pin a release or `DOCKMA_INSTALL_DIR` to install elsewhere. Rosetta is optional, for amd64 images. If `DOCKER_HOST` is set (Lima does this), it overrides the context.
{.note}

### Check that it runs {.sub}

```console
$ dockma status
state:    running
docker:   ready (/Users/you/.dockma/docker.sock)
uptime:   12m 4s
vm:       6 CPUs, 4096 MiB, kernel {kernel}
agent:    connected 0.7.2
ports:    8080, 1053/udp
daemon:   pid 55658 0.7.0
```

### From source {.sub}

```sh {label="Copy the build-from-source commands"}
# 1. Build the guest kernel and initramfs (needs an existing arm64 Docker engine).
make guest
make install-guest            # copies vm/out/* to ~/.dockma/guest/

# 2. Build, sign and install the CLI to ~/.local/bin/dockma
make install

# 3. Start the VM
dockma start

# 4. Point the docker CLI at dockma
docker context use dockma     # created by `dockma start`
# or: export DOCKER_HOST=unix://$HOME/.dockma/docker.sock
docker run --rm hello-world
```

You also need Xcode with Swift 6.4, and an arm64 Docker engine with buildx for the first guest build.
{.note}

## Before you switch {#limits}

dockma is in early development. It runs only on Apple Silicon, and it is tested only on macOS 27. You can install it, use it every day and report issues. If you need a tool that is ready for production, use [Colima](https://github.com/abiosoft/colima).

- Only your home directory is shared with the VM. `docker run -v` with a path outside it, such as `/tmp`, mounts an empty directory.
- SCTP ports are not forwarded.
- The guest's root filesystem is in RAM (about 163 MB), and nothing gives unused guest memory back to the Mac yet.
{.facts}

[All known limitations]({repo}/blob/main/README.md#limitations)
