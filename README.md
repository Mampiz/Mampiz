<h1 align="center">Josep Mampel Marqués</h1>

<p align="center">
  <sub><b>Go</b> · <b>Kubernetes</b> · Platform engineering · Automotive firmware</sub>
</p>

<br>

## About

I got into this because I liked taking things apart to see why they broke. That instinct got me into automotive: bootloaders, AUTOSAR, diagnostics, secure boot. A world where you can't just redeploy on Friday afternoon, because your code is now inside somebody's car doing 120 on the AP-7.

Somewhere along the way I discovered platform engineering and realised the cloud people had reinvented everything I already knew, but with better tooling and much nicer error messages. Signed firmware? Signed container images. A bootloader refusing to run unverified code? Admission webhook. Watchdog timer? Liveness probe. So now I do both, and I'm slowly leaning cloud-ward.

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

Every image below is a real recording from the repository it sits next to.

<table>
  <tr>
    <td width="44%" valign="top">
      <a href="https://github.com/Mampiz/provenance-gate"><img src="https://raw.githubusercontent.com/Mampiz/provenance-gate/main/docs/assets/verify-f3.gif" alt="Three admission attempts: a genuine build admitted, an unsigned image rejected, and a genuinely signed image from the wrong workflow also rejected"/></a>
    </td>
    <td valign="top">

### [provenance-gate](https://github.com/Mampiz/provenance-gate)

`Go` · `Sigstore` · `admission control`

Admission control that ties a workload to the build that produced it. Not *this image is signed*, but *this image was built by the workflow that belongs to this service*.

The third attempt in that recording is the whole point: an image signed for real, by the same trusted builder, from the wrong workflow, refused anyway. A control that only catches unsigned images tells you nothing you didn't already know.

  </td>
  </tr>

  <tr>
    <td width="44%" valign="top">
      <a href="https://github.com/Mampiz/webapp-operator"><img src="https://raw.githubusercontent.com/Mampiz/webapp-operator/main/docs/assets/autoscaling.gif" alt="The operator reacting to load: the HorizontalPodAutoscaler adds replicas and the disruption budget follows"/></a>
    </td>
    <td valign="top">

### [webapp-operator](https://github.com/Mampiz/webapp-operator)

`Go` · `controller-runtime` · `Kubernetes`

A Kubernetes operator. You write one small `WebApp` resource and it takes care of the Deployment, the Service, the autoscaler and the disruption budget, forever.

Admission webhooks, Prometheus metrics, a Grafana dashboard, and scale numbers I actually measured instead of vibing.

  </td>
  </tr>

  <tr>
    <td width="44%" valign="top">
      <a href="https://github.com/Mampiz/idp-backstage"><img src="https://raw.githubusercontent.com/Mampiz/idp-backstage/main/docs/assets/template-form.png" alt="The Backstage scaffolder form a developer fills in to get a repository and a running workload"/></a>
    </td>
    <td valign="top">

### [idp-backstage](https://github.com/Mampiz/idp-backstage)

`Backstage` · `Argo CD` · `GitHub Actions`

An Internal Developer Platform. Fill in that form and, before you finish reading the confirmation page, you have a GitHub repo with CI *and* a live workload in Kubernetes.

My favourite part isn't the demo. It's the README section on what happens when it half-fails. Turns out that's the interesting engineering.

  </td>
  </tr>

  <tr>
    <td width="44%" valign="top">
      <a href="https://github.com/Mampiz/llm-gateway"><img src="https://raw.githubusercontent.com/Mampiz/llm-gateway/main/docs/assets/streaming.gif" alt="Tokens from a Claude model streaming through the gateway in OpenAI wire format"/></a>
    </td>
    <td valign="top">

### [llm-gateway](https://github.com/Mampiz/llm-gateway)

`Go` · `concurrency` · `Redis`

One OpenAI-compatible endpoint in front of every provider you use: routing, streaming, failover, distributed rate limiting, caching and per-provider metrics. Your client never learns which vendor answered.

Started as an excuse to write concurrent Go harder than a worker-pool tutorial. Ended at v1.0.0 with a Helm chart and a published container.

  </td>
  </tr>

  <tr>
    <td width="44%" valign="top">
      <a href="https://github.com/Mampiz/birdvision"><img src="https://raw.githubusercontent.com/Mampiz/birdvision/main/docs/images/image-detection.jpg" alt="The detector labelling bird species in a photograph, with confidence scores"/></a>
    </td>
    <td valign="top">

### [BirdVision](https://github.com/Mampiz/birdvision)

`YOLO12` · `FastAPI` · `React` · `AWS`

My final degree project at UPC, built with a local environmental association. Point a camera at a drinking trough, or upload a video, and it tells you which bird species showed up, where and when.

Two-stage YOLO12 training (101 species, mAP@0.5 of 0.910 on my own validation split) and an RTMP→HLS pipeline that draws boxes on a live stream. [Live demo](https://automatic-bird-identification-syste.vercel.app).

  </td>
  </tr>

  <tr>
    <td colspan="2" valign="top">

### [mampiz.dev](https://github.com/Mampiz/mampiz.dev)

`Astro` · `Tailwind` · `GitHub Pages`

My portfolio: one static page, no client framework, a few kilobytes of inline JavaScript, and the same real recordings you see above instead of stock illustrations. [Have a look](https://mampiz.github.io/mampiz.dev/).

  </td>
  </tr>
</table>

<br>

## Proof it runs

<!-- proof:start -->

| | CI | Latest release | Tests |
|---|---|---|---|
| **[provenance-gate](https://github.com/Mampiz/provenance-gate)** | [![ci](https://github.com/Mampiz/provenance-gate/actions/workflows/ci.yml/badge.svg)](https://github.com/Mampiz/provenance-gate/actions/workflows/ci.yml) | unreleased | 23 |
| **[webapp-operator](https://github.com/Mampiz/webapp-operator)** | [![ci](https://github.com/Mampiz/webapp-operator/actions/workflows/test.yml/badge.svg)](https://github.com/Mampiz/webapp-operator/actions/workflows/test.yml) | `v1.0.0` | 42 |
| **[llm-gateway](https://github.com/Mampiz/llm-gateway)** | [![ci](https://github.com/Mampiz/llm-gateway/actions/workflows/tests.yml/badge.svg)](https://github.com/Mampiz/llm-gateway/actions/workflows/tests.yml) | `v1.0.0` | 215 |
| **[idp-backstage](https://github.com/Mampiz/idp-backstage)** | [![ci](https://github.com/Mampiz/idp-backstage/actions/workflows/go.yml/badge.svg)](https://github.com/Mampiz/idp-backstage/actions/workflows/go.yml) | unreleased | 62 |

<!-- proof:end -->

<p align="center">
  <sub>Regenerated weekly by <a href="scripts/proof.py">a script in this repo</a>.
  The badges are served by GitHub Actions itself, so they cannot go stale or
  disappear with somebody else's hosting.</sub>
</p>

<br>

## Language mix

<p align="center">
  <img src="docs/assets/languages.svg" width="860"
       alt="Language breakdown across public repositories: Go 48.8%, Shell 12.4%, TypeScript 10.4%, Python 7.9%, JavaScript 7.2%, Astro 5.2%, Makefile 2.6%, Java 2.0%.">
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
  <sub>Barcelona · open to remote</sub>
</p>
