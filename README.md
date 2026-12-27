<h1 align="center">Josep Mampel Marqués</h1>

<p align="center">
  <sub><b>Go</b> · <b>Kubernetes</b> · Platform engineering · Automotive firmware</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/now-Software%20Engineer%20%40%20NXP-1f2937?style=flat-square" alt="Software Engineer at NXP">
  <img src="https://img.shields.io/badge/based%20in-Barcelona%20·%20open%20to%20remote-1f2937?style=flat-square" alt="Barcelona, open to remote">
  <a href="https://mampiz.github.io/mampiz.dev/"><img src="https://img.shields.io/badge/portfolio-mampiz.dev-0ea5e9?style=flat-square" alt="Portfolio"></a>
  <a href="https://linkedin.com/in/josep-mampel-marques"><img src="https://img.shields.io/badge/LinkedIn-connect-0a66c2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
</p>

<br>

## About

I got into this because I liked taking things apart to see why they broke. That instinct got me into automotive: bootloaders, AUTOSAR, diagnostics, secure boot. A world where you can't just redeploy on Friday afternoon, because your code is now inside somebody's car doing 120 on the AP-7.

Somewhere along the way I discovered platform engineering and realised the cloud people had reinvented everything I already knew, but with better tooling and much nicer error messages. Signed firmware? Signed container images. A bootloader refusing to run unverified code? Admission webhook. Watchdog timer? Liveness probe. So now I do both.

What I actually enjoy is the unglamorous half: the failure path, the runbook, the error message somebody has to read at three in the morning. Everyone gets the demo working. I'm from Barcelona, so I do all this in Spanish, Catalan and English, and I will complain about mutable image tags in all three.

<br>

## Toolbox

<table>
  <tr>
    <td width="190"><b>Every day, happily</b></td>
    <td><a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=go,kubernetes,docker,linux,git,bash&theme=dark" alt="Go, Kubernetes, Docker, Linux, Git, Bash"/></a></td>
  </tr>
  <tr>
    <td><b>At work, in automotive</b></td>
    <td><a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=c,cpp,python&theme=dark" alt="C, C++, Python"/></a></td>
  </tr>
  <tr>
    <td><b>Also comfortable with</b></td>
    <td><a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=ts,react,astro,tailwind,postgres,redis,kafka,fastapi,nginx,aws,prometheus,grafana,githubactions&theme=dark" alt="TypeScript, React, Astro, Tailwind, Postgres, Redis, Kafka, FastAPI, Nginx, AWS, Prometheus, Grafana, GitHub Actions"/></a></td>
  </tr>
  <tr>
    <td><b>Currently learning</b></td>
    <td><a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=terraform&theme=dark" alt="Terraform"/></a></td>
  </tr>
</table>

<br>

## What I've been building

<table>
  <tr>
    <td width="50%" valign="top">

### [platform-infra](https://github.com/Mampiz/platform-infra)

`Terraform` · `Argo CD` · `EKS`

Where the other projects stop being separate demos. Terraform builds the ground, Argo CD builds the rest from Git, and an empty cluster is a working platform in about five minutes.

CI builds the whole thing from nothing, then breaks it by hand to see who repairs it. Under two seconds, so far. The AWS half is written and tested, and waiting for its first real bill.

  </td>
    <td width="50%" valign="top">

### [inference-platform](https://github.com/Mampiz/inference-platform)

`Gateway API` · `KEDA` · `Kueue` · `DRA`

Serving language models without paying for GPUs that nobody is using. The model sleeps at zero replicas. Forty requests arrive at once, and all forty get an answer.

The GPUs are mock devices, and the README says so before you have to ask. What is real is the routing, the queueing and the scheduling.

  </td>
  </tr>
  <tr>
    <td width="50%" valign="top">

### [provenance-gate](https://github.com/Mampiz/provenance-gate)

`Go` · `Sigstore` · `admission control`

Admission control that ties a workload to the build that produced it. Not *this image is signed*, but *this image was built by the workflow that belongs to this service*.

The case that matters: an image signed for real, by the same trusted builder, from the wrong workflow, refused anyway. A control that only catches unsigned images tells you nothing you didn't already know.

  </td>
    <td width="50%" valign="top">

### [webapp-operator](https://github.com/Mampiz/webapp-operator)

`Go` · `controller-runtime` · `Kubernetes`

A Kubernetes operator. You write one small `WebApp` resource and it takes care of the Deployment, the Service, the autoscaler and the disruption budget, forever.

Admission webhooks, Prometheus metrics, a Grafana dashboard, and scale numbers I actually measured instead of vibing.

  </td>
  </tr>
  <tr>
    <td width="50%" valign="top">

### [idp-backstage](https://github.com/Mampiz/idp-backstage)

`Backstage` · `Argo CD` · `GitHub Actions`

An Internal Developer Platform. Fill in that form and, before you finish reading the confirmation page, you have a GitHub repo with CI *and* a live workload in Kubernetes.

My favourite part isn't the demo. It's the README section on what happens when it half-fails. Turns out that's the interesting engineering.

  </td>
    <td width="50%" valign="top">

### [llm-gateway](https://github.com/Mampiz/llm-gateway)

`Go` · `concurrency` · `Redis`

One OpenAI-compatible endpoint in front of every provider you use: routing, streaming, failover, distributed rate limiting, caching and per-provider metrics. Your client never learns which vendor answered.

Started as an excuse to write concurrent Go harder than a worker-pool tutorial. Ended at v1.0.0 with a Helm chart and a published container.

  </td>
  </tr>
  <tr>
    <td width="50%" valign="top">

### [BirdVision](https://github.com/Mampiz/birdvision)

`YOLO12` · `FastAPI` · `React` · `AWS`

My final degree project at UPC, built with a local environmental association. Point a camera at a drinking trough, or upload a video, and it tells you which bird species showed up, where and when.

Two-stage YOLO12 training (101 species, mAP@0.5 of 0.910 on my own validation split) and an RTMP→HLS pipeline that draws boxes on a live stream. [Live demo](https://automatic-bird-identification-syste.vercel.app).

  </td>
    <td width="50%" valign="top">

### [mampiz.dev](https://github.com/Mampiz/mampiz.dev)

`Astro` · `Tailwind` · `GitHub Pages`

My portfolio: one static page, no client framework, a few kilobytes of inline JavaScript, and real recordings of each project instead of stock illustrations. [Have a look](https://mampiz.github.io/mampiz.dev/).

  </td>
  </tr>
</table>

## Proof it runs

<!-- proof:start -->

| | CI | Latest release | Tests |
|---|---|---|---|
| **[provenance-gate](https://github.com/Mampiz/provenance-gate)** | [![ci](https://github.com/Mampiz/provenance-gate/actions/workflows/ci.yml/badge.svg)](https://github.com/Mampiz/provenance-gate/actions/workflows/ci.yml) | `v0.1.0` | 23 |
| **[webapp-operator](https://github.com/Mampiz/webapp-operator)** | [![ci](https://github.com/Mampiz/webapp-operator/actions/workflows/test.yml/badge.svg)](https://github.com/Mampiz/webapp-operator/actions/workflows/test.yml) | `v1.1.4` | 44 |
| **[llm-gateway](https://github.com/Mampiz/llm-gateway)** | [![ci](https://github.com/Mampiz/llm-gateway/actions/workflows/tests.yml/badge.svg)](https://github.com/Mampiz/llm-gateway/actions/workflows/tests.yml) | `v1.0.1` | 216 |
| **[idp-backstage](https://github.com/Mampiz/idp-backstage)** | [![ci](https://github.com/Mampiz/idp-backstage/actions/workflows/go.yml/badge.svg)](https://github.com/Mampiz/idp-backstage/actions/workflows/go.yml) | `v0.1.0` | 62 |

<!-- proof:end -->

The two platforms have no releases. Their proof is a run that starts from an empty cluster every time: [![platform-infra](https://github.com/Mampiz/platform-infra/actions/workflows/platform-e2e.yml/badge.svg)](https://github.com/Mampiz/platform-infra/actions/workflows/platform-e2e.yml) [![inference-platform](https://github.com/Mampiz/inference-platform/actions/workflows/e2e.yml/badge.svg)](https://github.com/Mampiz/inference-platform/actions/workflows/e2e.yml)

## Upstream, in my evenings

I also send fixes to the tools I use. The ones that got merged so far:

- **[kubebuilder #6207](https://github.com/kubernetes-sigs/kubebuilder/pull/6207)**: `kubebuilder edit --license none` deleted the header file and left the Makefile still pointing at it. Now the two stay in step.
- **[kubebuilder #6218](https://github.com/kubernetes-sigs/kubebuilder/pull/6218)**: moved the Go scaffold to controller-runtime v0.25.3 and regenerated the samples.
- **[kubebuilder #6198](https://github.com/kubernetes-sigs/kubebuilder/pull/6198)**: the CronJob tutorial test failed only when it ran across minute 1 of an hour, which is the most annoying kind of flaky. Gave the test reconciler a frozen clock and it stopped caring what time it is.
- **[Open Policy Agent #9599](https://github.com/open-policy-agent/opa/pull/9599)**: a comment in the middle of a `with` chain made `opa fmt` lose the indentation. It keeps it now.
- **[terraform-provider-azurerm #33891](https://github.com/hashicorp/terraform-provider-azurerm/pull/33891)**: the AKS docs promised you could leave `revisions` empty. The schema disagreed. Now they agree.

## Language mix

<p align="center">
  <img src="docs/assets/languages.svg" width="860"
       alt="Language breakdown across public repositories: Go 51.1%, Shell 13.5%, Python 8.6%, JavaScript 7.8%, TypeScript 6.7%, Astro 6.1%, Makefile 2.9%, Go Template 1.4%.">
</p>

<p align="center">
  <sub>Byte counts straight from the GitHub API, regenerated weekly by
  <a href="scripts/languages.py">a script in this repo</a> rather than a hosted stats card,
  so it cannot break when somebody else's free tier does.</sub>
</p>

---

<p align="center">
  <a href="https://linkedin.com/in/josep-mampel-marques"><img src="https://skillicons.dev/icons?i=linkedin&theme=dark" alt="LinkedIn"/></a>
  &nbsp;
  <a href="mailto:josepmampel20@gmail.com"><img src="https://skillicons.dev/icons?i=gmail&theme=dark" alt="Email"/></a>
  &nbsp;
  <a href="https://github.com/Mampiz"><img src="https://skillicons.dev/icons?i=github&theme=dark" alt="GitHub"/></a>
</p>

<p align="center">
  <sub>Barcelona · open to remote · happy to talk about embedded, platform or backend roles</sub>
</p>
