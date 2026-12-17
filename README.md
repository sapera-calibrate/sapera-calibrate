<img src="./assets/banner.svg" width="100%" alt="66 6C 61 6D 65 6C. I build systems where trust cannot be assumed. AI agents, cryptography, developer tools." />

<div align="center">

<a href="https://www.schizorithm.xyz/"><img src="https://img.shields.io/badge/site-schizorithm.xyz-0D1117?style=flat-square&labelColor=0D1117&color=161B22" alt="site" /></a>
<a href="https://x.com/m_1m1_c"><img src="https://img.shields.io/badge/x-@m__1m1__c-0D1117?style=flat-square&labelColor=0D1117&color=161B22&logo=x&logoColor=22D3EE" alt="x" /></a>
<a href="https://www.linkedin.com/in/parag707subreal/"><img src="https://img.shields.io/badge/linkedin-161B22?style=flat-square" alt="linkedin" /></a>
<a href="mailto:paragchoudhary3134@gmail.com"><img src="https://img.shields.io/badge/mail-161B22?style=flat-square&logo=gmail&logoColor=FF5F1F" alt="mail" /></a>

</div>

<br>

I build the parts of a system that have to hold up when nobody trusts anybody: proof that an AI agent did what it says, the real cost of a code change, a record of work done on a building site, the identity of an image.

Right now I am building **StrayInk** and I am CTO at **HomeCRU**. Before that, security systems and encryption.

<br>

<img src="./assets/head-ongoing.svg" width="100%" alt="Ongoing" />

**StrayInk** · verification for AI agents<br>
An agent says `done`. Today you take its word. StrayInk turns that claim into something a stranger can check.

- **Claims, not logs.** A log shows the agent called an API. StrayInk checks that the outside system reached the state the agent claims: the row changed, the email went out, the payment settled, the commit landed, the transaction is on-chain.
- **Receipts.** Each checked claim becomes an Ed25519-signed receipt, batched into a Merkle tree. The format is small in tokens and in bytes, so an agent can hand it to a human or to a sub-agent, and anyone can verify it offline.
- **A chain of readers.** Everyone who sees a receipt is added to it in order, like commit history. The order of who saw what is part of the record.
- **Seal & Drift.** Harness files are checked against a signed list before an agent loads them. A drift counter then tracks when the agent steps away from that harness.
- **Spec before code.** The protocol lives in its own repo. The proof that the spec is enough is a second verifier written from the spec alone.
- **Paid per call** with x402, so agents can buy verification without an account.

**STROMA** · generative art<br>
A set of generative artworks where a fungus takes over a host body. One 64-digit hash decides everything. The fungus is not drawn, it is grown: a simulation where tips eat, branch, avoid crowds, fuse, digest the tissue, and fruit through the skin. Each piece is one moment of that life: Latent, Summit, Eruption or Sporulation. The growth engine is pure arithmetic and built to be bit-exact, so the same hash grows the same organism on any machine. p5.js · WebGL · GLSL · my own 256-bit generator, JMAX-256.

**HomeCRU construction planner**<br>
A model drafts the work plan for a house. The model does not get the last word. The plan becomes a dependency graph and is checked against trade-order rules from real site practice. One broken rule rejects the plan and shows the reason to a human. A second model writes the same rules on its own, and a human settles every point where the two differ.

**schizorithm**<br>
My site, where the art lives. [schizorithm.xyz](https://www.schizorithm.xyz/)

<br>

<img src="./assets/head-work.svg" width="100%" alt="Work" />

| | What it is | Built with |
| :-- | :-- | :-- |
| **StrayInk**<br><sub>building</sub> | Verification layer for AI agent execution. An agent says `done`; StrayInk turns that claim into a signed, Merkle-batched receipt that anyone can check without trusting the agent or its vendor. | Python · FastAPI · TypeScript · Ed25519 · x402 |
| **HomeCRU**<br><sub>CTO · pilot</sub> | Construction management for real crews on real sites. Attendance by supervisor, camera and GPS. Work plans built from a trade-order rule graph. Stage-paid escrow. | React Native · Expo · Supabase · Razorpay · LLM planning |
| **CruCam**<br><sub>HomeCRU</sub> | Android app for rough on-site room measurement with the ARCore Depth API. | Kotlin · ARCore |
| **Economic Diff Engine**<br><sub>building</sub> | GitHub App that reads a pull request, finds paid LLM calls, posts the cost per call, and flags unbounded loops around them. | Python · tree-sitter |
| **SaneSwarm**<br><sub>research</sub> | Drone swarm framework with chaotic routing. At 75% band jamming it keeps 0% dead links, where fixed routing loses about 60%. Python and Rust match byte for byte. | Python · Rust · fixed-point PWLCM |
| **OpticalSiphon / Fraktl** | Brand protection for indie designers. A 384-bit perceptual image hash, marketplace crawling, and takedown drafts. Agent-callable on Base, paid per call with x402. | Python · TypeScript · ERC-8004 · Base |
| **ETCH160 / PRISM**<br><sub>hackathon</sub> | 160-bit content hash with an on-chain provenance registry and ZK proofs. Built for a SuperRare hackathon. | Solidity · Cairo · circom / Groth16 · The Graph |
| **FlamelFusion**<br><sub>research</sub> | Key-based watermark for AI-generated images, spread across the Fourier domain so it survives crops and upscales. | Python |

<br>

<img src="./assets/head-stack.svg" width="100%" alt="Stack" />

<sub><b>LANGUAGES</b></sub><br>
<img src="https://skillicons.dev/icons?i=py,ts,js,rust,kotlin,solidity,html,css&theme=dark" alt="Python, TypeScript, JavaScript, Rust, Kotlin, Solidity, HTML, CSS" />

<sub><b>BACKEND & DATA</b></sub><br>
<img src="https://skillicons.dev/icons?i=fastapi,nodejs,express,postgres,supabase,redis,sqlite&theme=dark" alt="FastAPI, Node.js, Express, PostgreSQL, Supabase, Redis, SQLite" />

<sub><b>FRONTEND & MOBILE</b></sub><br>
<img src="https://skillicons.dev/icons?i=react,nextjs,vite,tailwind,androidstudio,gradle,p5js&theme=dark" alt="React, Next.js, Vite, Tailwind, Android Studio, Gradle, p5.js" />

<sub><b>INFRA & TOOLS</b></sub><br>
<img src="https://skillicons.dev/icons?i=docker,githubactions,vercel,git,linux&theme=dark" alt="Docker, GitHub Actions, Vercel, Git, Linux" />

<br>

<img src="./assets/rule.svg" width="100%" alt="" />

<br>

<img src="./assets/streak.svg" width="100%" alt="GitHub contribution record: total contributions, longest streak, current streak." />

<div align="center">

<sub>Open to building, research and collaborations · <a href="mailto:paragchoudhary3134@gmail.com">paragchoudhary3134@gmail.com</a></sub>

<br><br>

<samp><b>Bazinga.</b></samp>

</div>
