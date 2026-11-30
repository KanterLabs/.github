<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KanterLabs/.github/main/assets/brand/kanterlabs-lockup-dark.svg">
  <img src="https://raw.githubusercontent.com/KanterLabs/.github/main/assets/brand/kanterlabs-lockup-light.svg" alt="KanterLabs: Zeus, a black English lop rabbit, beside the KanterLabs wordmark" width="440">
</picture>

**Developer tools, self-hosted platforms, and practical software, built with
the infrastructure to run them.**

[![Website](https://img.shields.io/badge/shanekanterman.dev-visit-111?style=for-the-badge)](https://shanekanterman.dev/)

<img src="https://img.shields.io/badge/Rust-b7410e?style=flat-square&logo=rust&logoColor=white" alt="Rust"> <img src="https://img.shields.io/badge/Go-00add8?style=flat-square&logo=go&logoColor=white" alt="Go"> <img src="https://img.shields.io/badge/TypeScript-3178c6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript"> <img src="https://img.shields.io/badge/JavaScript-c9a400?style=flat-square&logo=javascript&logoColor=white" alt="JavaScript"> <img src="https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Svelte-ff3e00?style=flat-square&logo=svelte&logoColor=white" alt="Svelte"><br>
<img src="https://img.shields.io/badge/Proxmox-e57000?style=flat-square&logo=proxmox&logoColor=white" alt="Proxmox"> <img src="https://img.shields.io/badge/k3s-ffc61c?style=flat-square&logo=k3s&logoColor=white" alt="k3s"> <img src="https://img.shields.io/badge/Docker-2496ed?style=flat-square&logo=docker&logoColor=white" alt="Docker"> <img src="https://img.shields.io/badge/Caddy-1f88c0?style=flat-square&logo=caddy&logoColor=white" alt="Caddy"> <img src="https://img.shields.io/badge/Cloudflare-f38020?style=flat-square&logo=cloudflare&logoColor=white" alt="Cloudflare"> <img src="https://img.shields.io/badge/Tailscale-242424?style=flat-square&logo=tailscale&logoColor=white" alt="Tailscale"> <img src="https://img.shields.io/badge/GitHub_Actions-2088ff?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"> <img src="https://img.shields.io/badge/GNOME-4a86cf?style=flat-square&logo=gnome&logoColor=white" alt="GNOME">

[**Featured**](#featured-helm) · [**Projects**](#projects) · [**Infrastructure**](#infrastructure) · [**How we work**](#how-we-work)

</div>

KanterLabs is an independent product and infrastructure studio founded and
operated by [Shane Kanterman](https://shanekanterman.dev/). The work spans
Linux systems, networking, continuous delivery, developer tooling, and
user-facing applications, with an emphasis on clear boundaries, repeatable
operations, and honest documentation.

<table>
<tr>
<td width="33%" valign="top">

### 🛠️ Developer tools
Software that makes delivery faster and easier to inspect.

</td>
<td width="33%" valign="top">

### 🏗️ Self-hosted platforms
Deployment and operations you own and can understand end to end.

</td>
<td width="33%" valign="top">

### 🖥️ Practical apps
Desktop and web software that runs on the platform under real constraints.

</td>
</tr>
</table>

## Featured: Helm

<div align="center">

<a href="https://github.com/KanterLabs/helm"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KanterLabs/helm/main/docs/assets/hero-dark.svg">
  <img src="https://raw.githubusercontent.com/KanterLabs/helm/main/docs/assets/hero-light.svg" alt="Helm: a task moving across a Backlog, Ready, In progress, and Done board" width="820">
</picture></a>

**[Helm](https://github.com/KanterLabs/helm): the self-hosted project board where humans and agents ship work together.**<br>
A focused Kanban workspace for people, and a stable, auditable API for agents to claim, update, and finish tasks without sharing a human login.

[![Go](https://img.shields.io/badge/Go-00ADD8?logo=go&logoColor=white)](https://github.com/KanterLabs/helm)
[![Svelte](https://img.shields.io/badge/Svelte-TypeScript-FF3E00?logo=svelte&logoColor=white)](https://github.com/KanterLabs/helm)
[![SQLite](https://img.shields.io/badge/SQLite-WAL-003B57?logo=sqlite&logoColor=white)](https://github.com/KanterLabs/helm)
[![Docker](https://img.shields.io/badge/Docker-one_container-2496ED?logo=docker&logoColor=white)](https://github.com/KanterLabs/helm#quick-start)

</div>

<table>
<tr>
<td width="50%" valign="top"><b>🤖 Agents as teammates.</b> Each agent gets its own identity and a project-scoped token. Leased claims, live progress, and an event feed show what every agent is doing.</td>
<td width="50%" valign="top"><b>🗂️ Boards that stay out of the way.</b> Backlog, Ready, In progress, Blocked, and Done, with drag-and-drop or keyboard moves and <kbd>Ctrl</kbd> + <kbd>K</kbd> to switch projects.</td>
</tr>
<tr>
<td width="50%" valign="top"><b>🐞 A built-in bug tracker.</b> Actual vs. expected behavior, repro steps, severity triage, and reopen-on-regression.</td>
<td width="50%" valign="top"><b>🔒 Secure by default.</b> One unprivileged container with a read-only root filesystem, hashed tokens shown once, and local, Cloudflare Access, or Tailnet sign-in.</td>
</tr>
</table>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KanterLabs/helm/main/docs/assets/agent-loop-dark.svg">
  <img src="https://raw.githubusercontent.com/KanterLabs/helm/main/docs/assets/agent-loop-light.svg" alt="Agent work loop: discover, claim, pulse progress, finish" width="720">
</picture>

</div>

```bash
git clone https://github.com/KanterLabs/helm.git && cd helm && docker compose up --build --detach
```

<p align="center"><a href="https://github.com/KanterLabs/helm"><b>View Helm on GitHub →</b></a></p>

## Projects

### Desktop

| Project | What it is | Stack |
| --- | --- | --- |
| **[NFL Scores](https://github.com/KanterLabs/nfl-scores)** | Live NFL scores and an animated, drawn-on-the-field gamecast for GNOME Shell. Press <kbd>Super</kbd> + <kbd>F</kbd> and it's there. | GJS · Cairo |
| **[ActionView](https://github.com/KanterLabs/ActionView)** | Our self-hosted GitHub Actions runners, live in the GNOME top bar: running and queued jobs, capacity, and notifications when a run fails or a job is stuck. | GJS · Cairo |
| **[ncspot](https://github.com/KanterLabs/ncspot)** | A visually expressive fork of the ncspot terminal Spotify client. | Rust · TUI |

### Self-hosted platforms

| Project | What it is | Stack |
| --- | --- | --- |
| **[Hostlet Core](https://github.com/KanterLabs/hostlet-core)** | Turn GitHub repositories into live apps on your own Linux server: builds, containers, routing, health checks, and rollback. *Pre-1.0 beta.* | Rust · Next.js |
| **[Helm](https://github.com/KanterLabs/helm)** | An open-source project board and roadmap with scoped agent automation, built for you to run on your own server. | Go · Svelte |

### Web

| Project | What it is | Stack |
| --- | --- | --- |
| **[Portfolio](https://github.com/KanterLabs/portfolio)** | The source and infrastructure case studies behind Shane's portfolio, live at [shanekanterman.dev](https://shanekanterman.dev/). | TypeScript |

Projects are at different stages of development. Each repository's README is
the source of truth for its current status, supported platforms, and usage.

## Infrastructure

KanterLabs runs a small Proxmox-based Linux platform. Public traffic enters
through Cloudflare and a shared Caddy edge before reaching isolated application
workloads. Private services use a separate Tailscale path, and management
access is not treated as application ingress.

```mermaid
flowchart LR
    users(["🌐 Public users"]) --> cf["Cloudflare"]
    cf --> edge["Caddy edge"]
    edge --> apps["Public app workloads"]

    team(["🔒 Private access"]) --> ts["Tailscale"]
    ts --> priv["Private services"]

    subgraph host["Proxmox Linux platform"]
        edge
        apps
        priv
    end

    classDef ext fill:#f38020,stroke:#c2600f,color:#fff
    classDef edgeC fill:#1f88c0,stroke:#166a96,color:#fff
    classDef pub fill:#2e7d32,stroke:#1b5e20,color:#fff
    classDef prv fill:#37474f,stroke:#263238,color:#fff
    class cf ext
    class edge edgeC
    class apps pub
    class ts,priv prv
```

GitHub Actions jobs run on a dedicated k3s environment. Actions Runner
Controller creates an ephemeral runner pod on demand, the pod handles exactly
one job with its own Docker daemon, and the job environment is removed
afterward.

```mermaid
sequenceDiagram
    autonumber
    participant GH as GitHub Actions
    participant ARC as ARC on k3s
    participant Pod as Ephemeral runner pod
    GH->>ARC: Job queued
    ARC->>Pod: Create a fresh pod with its own Docker daemon
    Pod->>GH: Register and pick up one job
    Pod->>Pod: Build, test, and validate the release
    Pod-->>GH: Report results
    ARC->>Pod: Tear down, nothing persists
```

### Watching the fleet: ActionView

<table>
<tr>
<td width="46%" valign="top"><a href="https://github.com/KanterLabs/ActionView"><img src="https://raw.githubusercontent.com/KanterLabs/ActionView/main/docs/assets/menu.png" alt="ActionView dropdown in the GNOME top bar: a running job with live timer and CPU/memory, a queued job flagged slower than p95, trend sparklines, runner capacity, and recent runs"></a></td>
<td valign="top">

**[ActionView](https://github.com/KanterLabs/ActionView)** puts that runner
fleet in the GNOME top bar. A badge shows what's running and queued, and turns
red on a failure you haven't seen. When the data is stale or the dashboard is
unreachable, it says so instead of showing "all quiet".

- Running jobs with live timers, the runner, and CPU and memory.
- Queued jobs, flagged when they wait longer than that repo's p95.
- Notifications for failures, stuck queues, and alerts. A failed matrix run
  is one notification, not six.
- It is a read-only client of the fleet dashboard, so there are no GitHub or
  Kubernetes tokens on the desktop.

<img src="https://raw.githubusercontent.com/KanterLabs/ActionView/main/docs/assets/notification.png" alt="GNOME notification: a build queued for 7 minutes with no runner picking it up" width="100%">

Every screenshot is a real render from its CI, which runs a headless
gnome-shell against sanitized fleet data.

</td>
</tr>
</table>

### Gitea Actions: one disposable VM per job

Repositories hosted in our Gitea run CI on **ActionRunners**. Every job gets its
own Proxmox VM, cloned from a pinned template for that one job and destroyed
when it finishes. A thin controller polls Gitea instead of taking webhooks,
admits work through a single capacity ledger, and keeps runner registration on
its own host: the only thing that enters a job VM is one single-use runner
file. Job VMs can reach the Git server and the public web, and nothing else.

```mermaid
sequenceDiagram
    autonumber
    participant G as Gitea Actions
    participant C as Controller
    participant P as Proxmox
    participant VM as Job VM
    C->>G: Poll for waiting jobs every 5 seconds
    C->>C: Admit through one capacity ledger
    C->>P: Linked clone from a pinned template
    C->>VM: Write one single-use runner file
    VM->>G: Pick up exactly one job
    VM-->>G: Report results, then power off
    C->>P: Destroy the VM and delete its runner
```

<div align="center">

<img src="https://raw.githubusercontent.com/KanterLabs/.github/main/assets/actionrunners/board-live.gif" alt="The ActionRunners dashboard updating live: queued jobs are admitted, VMs boot and pick up their jobs, progress bars fill, and finished jobs move to the last column" width="820">

<sub>The ActionRunners board, live. A real render of the dashboard driven by synthetic demo data.</sub>

</div>

- **Fast enough to be invisible:** in its first week the platform created 778
  single-job VMs, with a median of 16.6 seconds from admission to a ready VM.
- **Every job in its stage:** queued, provisioning, ready, running, or
  finished, and a queued job says why it is waiting.
- **Nothing to steal from the dashboard:** the controller pushes snapshots to
  it, so it holds no Proxmox or Gitea credentials.
- **Crash-safe cleanup:** an independent janitor reclaims any VM that is
  stopped, expired, or untracked.

The platform is built around a few operating principles:

| Principle | In practice |
| --- | --- |
| **Separate trust boundaries** | Public, private, and management paths never share a route. |
| **One front door** | Application ingress is centralized instead of exposing workloads directly. |
| **Disposable CI** | Every job gets a clean environment instead of a shared, persistent runner: a fresh pod for GitHub, a fresh VM for Gitea. |
| **Config in Git, secrets out** | Infrastructure changes are reviewed in Git; credentials live outside it and go only where needed. |
| **Explicit over magic** | Changes favor visible validation and recovery paths over hidden automation. |

> This is intentionally an architecture-level view. Network addresses,
> internal endpoints, capacity, credentials, and recovery procedures are not
> public documentation.

## How we work

- Build product code and the delivery path together.
- Prefer small systems with explicit ownership and failure boundaries.
- Minimize persistent privilege and state in automation.
- Document limitations as carefully as capabilities.

<div align="center">

**Learn more about the work and its operator at [shanekanterman.dev](https://shanekanterman.dev/).**

</div>
