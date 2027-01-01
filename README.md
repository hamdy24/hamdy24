<!--
  HAMDY AOUF | GitHub Profile README
  Visual direction: dark engineering portfolio
-->

<div align="center">
  <img width="100%" src="./assets/header.svg" alt="Hamdy Aouf | Mobile Engineer, Flutter and Android" />

  <p>
    <a href="https://hamdy-aouf.duckdns.org">
      <img src="https://img.shields.io/badge/PORTFOLIO-Visit%20my%20work-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio"/>
    </a>
    <a href="https://www.linkedin.com/in/hamdy-aouf">
      <img src="https://img.shields.io/badge/LINKEDIN-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
    </a>
    <a href="mailto:hamdy.aouf.dev@gmail.com">
      <img src="https://img.shields.io/badge/EMAIL-Say%20hello-171717?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
    </a>
  </p>

  <p>
    I build mobile products, work close to the backend, and enjoy the tricky parts where apps meet real systems.
    <br/>
    My main tools are <strong>Flutter</strong> and <strong>Kotlin</strong>.
  </p>

  <p>
    <a href="#featured-work">Featured work</a> ·
    <a href="#under-the-hood">Under the hood</a> ·
    <a href="#product-work">Product work</a> ·
    <a href="#open-source">Open source</a> ·
    <a href="#my-toolkit">Toolkit</a>
  </p>
</div>

---

<h2 align="center">FEATURED WORK</h2>
<p align="center">A few projects and engineering problems worth a closer look.</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>01 / POS NFC Bridge</h3>
      <p><strong>Kotlin · Android SDK · Flutter</strong></p>
      <p>
        Connected a Flutter app to the NFC capabilities of Wisecards T80/Z85 POS terminals.
        I built the native Kotlin layer around the vendor SDK, tested it on physical devices,
        and worked with the vendor team to resolve integration blockers.
      </p>
      <p>
        <img src="https://img.shields.io/badge/PROFESSIONAL%20WORK-Shipped-238636?style=flat-square" alt="Shipped"/>
        <img src="https://img.shields.io/badge/NFC-Read%20%2F%20Write-1f6feb?style=flat-square" alt="NFC read and write"/>
      </p>
      <p><sub>Company-owned source code.</sub></p>
    </td>
    <td width="50%" valign="top">
      <h3>02 / Rukn</h3>
      <p><strong>Flutter · Riverpod · Supabase · Firebase</strong></p>
      <p>
        A shared space for couples, families, partners, or teams to manage inventory,
        goals, shopping lists, and purchases together. Built with real-time sync,
        role-based workspaces, and an offline shopping mode.
      </p>
      <p>
        <img src="https://img.shields.io/badge/PERSONAL%20PROJECT-In%20development-8957e5?style=flat-square" alt="In development"/>
        <a href="https://github.com/hamdy24/rukn">
          <img src="https://img.shields.io/badge/SOURCE-GitHub-171717?style=flat-square&logo=github" alt="Rukn source code"/>
        </a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>03 / Goalink</h3>
      <p><strong>Kotlin · Jetpack Compose · Spring Boot</strong></p>
      <p>
        A native Android team project-management app. The interesting parts include
        resolving authentication race conditions, building a Kotlin backend,
        and setting up a multi-workflow GitHub Actions release pipeline.
      </p>
      <p>
        <img src="https://img.shields.io/badge/ANDROID-Native-3DDC84?style=flat-square&logo=android&logoColor=black" alt="Native Android"/>
        <img src="https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
      </p>
      <p><sub>Published on Google Play.</sub></p>
    </td>
    <td width="50%" valign="top">
      <h3>04 / 3afya</h3>
      <p><strong>Flutter · Django · Python · Gemini API</strong></p>
      <p>
        A patient-doctor platform for managing health history and sharing medical
        information. I built the app and backend, including AI chat flows,
        OCR-based document analysis, and structured AI-generated insights.
      </p>
      <p>
        <img src="https://img.shields.io/badge/FLUTTER-Mobile-02569B?style=flat-square&logo=flutter" alt="Flutter"/>
        <img src="https://img.shields.io/badge/BACKEND-Django-092E20?style=flat-square&logo=django" alt="Django"/>
      </p>
    </td>
  </tr>
</table>

---

<h2 align="center">UNDER THE HOOD</h2>
<p align="center">A closer look at a few of the engineering decisions behind the projects.</p>

<details open>
  <summary><strong>POS terminal integration | Flutter to native Android</strong></summary>
  <br/>
  
  ```mermaid
  flowchart LR
      A["Flutter App"] --> B["Android Bridge"]
      B --> C["Kotlin Layer"]
      C --> D["POS Vendor SDK"]
      D --> E["NFC Card"]
  ```

  The Flutter app needed access to NFC card operations exposed by the terminal vendor's Android SDK. I handled the native layer and the communication between Flutter and the SDK.
</details>

<details>
  <summary><strong>Rukn | shared data and notifications</strong></summary>
  <br/>

  ```mermaid
  flowchart TB
      A["Flutter App"] --> B["Riverpod"]
      B --> C["Application Features"]
      C --> D["Supabase Auth"]
      C --> E["PostgreSQL + RLS"]
      E --> F["Supabase Realtime"]
      E --> G["Database Triggers"]
      G --> H["Firebase Cloud Messaging"]
  ```

  Supabase handles authentication, database access policies, and real-time updates. Database triggers dispatch push notifications through Firebase Cloud Messaging.
</details>

<details>
  <summary><strong>Goalink | automated checks and release workflow</strong></summary>
  <br/>

  ```mermaid
  flowchart TD
      A["Code change"] --> B["CI: tests and lint"]
      B --> C["Build and sign"]
      C --> D["Upload to Play internal track"]
      D --> E["Promote release"]
      E --> F["Manual Send for review"]
  ```

  The pipeline also has a workflow for updating store listing details as a draft.
</details>

---

<h2 align="center">PRODUCT WORK</h2>
<p align="center">Mobile apps built for real users, with the backend and delivery work that goes with them.</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Car Auction</h3>
      <p><strong>Flutter · Spring Boot · OpenAPI · CI/CD</strong></p>
      <p>
        Car marketplace and auction experience covering auction discovery,
        filtering, car details, purchase requests, and push notifications.
      </p>
      <ul>
        <li>Generated API clients from Swagger/OpenAPI specifications.</li>
        <li>Worked across Flutter, Spring Boot services, and deployment pipelines.</li>
        <li>Delivered an early production MVP in under six weeks.</li>
      </ul>
      <p>
        <img src="https://img.shields.io/badge/Google%20Play-1K%2B%20downloads-238636?style=flat-square&logo=googleplay&logoColor=white" alt="1K+ Google Play downloads"/>
      </p>
      <sub>Available on Google Play and the App Store.</sub>
    </td>
    <td width="50%" valign="top">
      <h3>Z-Store</h3>
      <p><strong>Flutter · Codemagic · Firebase Crashlytics</strong></p>
      <p>
        Two connected applications: a customer shopping app and a Flutter admin app.
        I worked on both sides, from product discovery and checkout to store operations
        and sales analytics.
      </p>
      <ul>
        <li>Customer catalog, cart, coupons, wishlist, tracking, and support.</li>
        <li>Admin product, offer, shipping, user, and sales management.</li>
        <li>Codemagic delivery pipelines, pagination, and Crashlytics.</li>
      </ul>
      <p>
        <img src="https://img.shields.io/badge/Google%20Play-500%2B%20downloads-238636?style=flat-square&logo=googleplay&logoColor=white" alt="500+ Google Play downloads"/>
      </p>
      <sub>Available on Google Play and the App Store.</sub>
    </td>
  </tr>
</table>

---

<h2 align="center">OPEN SOURCE</h2>

<div align="center">
  <h3>Ghost Logger</h3>
  <p><strong>A logging and diagnostics toolkit for Flutter and Dart.</strong></p>
  <p>
    <a href="https://pub.dev/packages/ghost_logger">
      <img src="https://img.shields.io/pub/v/ghost_logger?color=02569B&label=pub.dev&logo=dart" alt="Ghost Logger version"/>
    </a>
    <a href="https://pub.dev/packages/ghost_logger/score">
      <img src="https://img.shields.io/pub/points/ghost_logger?color=238636&label=pub%20points" alt="Ghost Logger pub points"/>
    </a>
    <a href="https://github.com/hamdy24/ghost_logger">
      <img src="https://img.shields.io/badge/Source-GitHub-171717?logo=github" alt="Ghost Logger repository"/>
    </a>
  </p>
</div>

I built Ghost Logger to make debugging easier when logs get long, sessions get complicated, or you need diagnostics from a real device.

<div align="center">

| Capability | What it does |
|:--|:--|
| Console logging | Colored output, emoji levels, and long-message chunking |
| File logging | Persistent logs organized by level and session |
| Export | Export the current session or all stored sessions |
| Retention | Automatically clean up old log files |
| Crash reporting | Pluggable interface for Crashlytics, Sentry, or a custom reporter |
| Output | Supports `print` and `developer.log` |

</div>

<p align="center">
  <img src="https://img.shields.io/badge/Platforms-Android%20%7C%20iOS%20%7C%20macOS%20%7C%20Windows%20%7C%20Linux-1f6feb?style=flat-square" alt="Supported platforms"/>
  <br/>
  <sub>File logging is not available on Web.</sub>
</p>

---

<h2 align="center">MY TOOLKIT</h2>

<div align="center">
  <h3>Mobile</h3>
  <img src="https://skillicons.dev/icons?i=flutter,dart,kotlin,androidstudio" alt="Mobile technologies"/>
  <br/><br/>
  <h3>Backend and data</h3>
  <img src="https://skillicons.dev/icons?i=spring,java,python,django,nodejs,postgres,mysql,mongodb,firebase,supabase" alt="Backend and database technologies"/>
  <br/><br/>
  <h3>Delivery and tooling</h3>
  <img src="https://skillicons.dev/icons?i=githubactions,docker,jenkins,gradle,git,github" alt="Development and delivery tools"/>
</div>

<p align="center">
  <sub>Also working with Riverpod, Cubit, BLoC, Provider, Jetpack Compose, Coroutines, Hilt, Flow, OpenAPI, Swagger, JUnit, Mockito, and Turbine.</sub>
</p>

---

<h2 align="center">A LITTLE ABOUT HOW I WORK</h2>

<table align="center">
  <tr>
    <td align="center" width="33%">
      <h2>8</h2>
      <strong>Projects led</strong>
      <br/>
      <sub>Across professional work</sub>
    </td>
    <td align="center" width="33%">
      <h2>40+</h2>
      <strong>Interns mentored</strong>
      <br/>
      <sub>Across multiple programs</sub>
    </td>
    <td align="center" width="33%">
      <h2>3</h2>
      <strong>Client markets</strong>
      <br/>
      <sub>Egypt, Ghana, and UAE</sub>
    </td>
  </tr>
</table>

I work across the development process, from understanding requirements and planning implementation to architecture decisions, code reviews, releases, and production support. I enjoy staying hands-on while helping a team move a product forward.

---

<h2 align="center">GITHUB ACTIVITY</h2>

<!-- ACTIVITY:START -->

<div align="center">
  <img width="100%" src="./assets/activity/2027.svg" alt="GitHub activity in 2027"/>
</div>

<details>
  <summary><strong>2026</strong></summary>
  <br/>
  <img width="100%" src="./assets/activity/2026.svg" alt="GitHub activity in 2026"/>
</details>

<details>
  <summary><strong>2025</strong></summary>
  <br/>
  <img width="100%" src="./assets/activity/2025.svg" alt="GitHub activity in 2025"/>
</details>

<details>
  <summary><strong>2024</strong></summary>
  <br/>
  <img width="100%" src="./assets/activity/2024.svg" alt="GitHub activity in 2024"/>
</details>

<details>
  <summary><strong>2023</strong></summary>
  <br/>
  <img width="100%" src="./assets/activity/2023.svg" alt="GitHub activity in 2023"/>
</details>

<details>
  <summary><strong>2022</strong></summary>
  <br/>
  <img width="100%" src="./assets/activity/2022.svg" alt="GitHub activity in 2022"/>
</details>

<details>
  <summary><strong>2021</strong></summary>
  <br/>
  <img width="100%" src="./assets/activity/2021.svg" alt="GitHub activity in 2021"/>
</details>

<!-- ACTIVITY:END -->

<p align="center">
  <sub>Updated daily. Open a year to see earlier activity.</sub>
</p>

---

<div align="center">
  <img width="100%" src="./assets/footer.svg" alt=""/>
  <h2>Have an interesting mobile problem?</h2>
  <p>I'm always happy to talk about Flutter, Android, integrations, or building a product from the ground up.</p>
  <p>
    <a href="https://hamdy-aouf.duckdns.org">
      <img src="https://img.shields.io/badge/EXPLORE-Portfolio-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio"/>
    </a>
    <a href="mailto:hamdy.aouf.dev@gmail.com">
      <img src="https://img.shields.io/badge/CONTACT-Email-171717?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
    </a>
  </p>
</div>
