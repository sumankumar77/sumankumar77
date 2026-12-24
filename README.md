<!-- HEADER -->
<a href="https://github.com/sumankumar77">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F766E,50:2563EB,100:7C3AED&height=220&section=header&text=Suman%20Kumar%20Kalluru&fontSize=62&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=AI%20Researcher%20and%20Applied%20AI%2FML%20Engineer%20(Full-Stack)&descAlignY=58&descSize=18" alt="Suman Kumar Kalluru, AI Researcher and Applied AI/ML Engineer (Full-Stack)" width="100%" />
</a>

<!-- TYPING INTRO -->
<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=2800&pause=900&color=2563EB&center=true&vCenter=true&width=820&lines=AI+Researcher+and+Applied+AI%2FML+Engineer;Building+AI+FPL+Manager+%E2%80%94+ML+%2B+optimisation;Researching+AI+for+scientific+data+%40+NHMFL;Built+Purplexity+%E2%80%94+AI+search+with+cited+sources;Python+%C2%B7+TypeScript+%C2%B7+LLMs+%C2%B7+AI+Agents+%C2%B7+RAG+%C2%B7+ML+%C2%B7+Evals" alt="AI Researcher and Applied AI/ML Engineer. Building AI FPL Manager. Researching AI for scientific data at NHMFL. Built Purplexity." />
</div>

<br />

<!-- LINKS -->
<div align="center">
  <a href="https://www.linkedin.com/in/suman-kumar-kalluru/"><img src="https://img.shields.io/badge/linkedin-suman--kumar--kalluru-0A66C2?style=for-the-badge" alt="LinkedIn" /></a>
  <a href="mailto:kallurusuman99@gmail.com"><img src="https://img.shields.io/badge/email-kallurusuman99%40gmail.com-0F766E?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <img src="https://komarev.com/ghpvc/?username=sumankumar77&style=for-the-badge&color=7C3AED&label=PROFILE+VIEWS" alt="Profile views" />
</div>

<br />

## 👋 Hello

I'm an **AI Researcher and Applied AI/ML Engineer (Full-Stack)** building practical, reliable AI systems with LLMs, RAG, agents and machine learning. I'm a researcher at the **National High Magnetic Field Laboratory (NHMFL)** and an Information Technology graduate of **Florida State University**.

I read research papers, experiment with new approaches and turn ideas into working systems. What interests me most is **closing the gap between cutting-edge AI research and systems that are useful, reliable and deployable** in the real world.

<br />

## 🔬 Research at NHMFL

I work on AI systems for **complex scientific and technical data**, making information easier to extract, structure, retrieve, validate and use.

<br />

## 🎯 What I work on

- 🧩 **End-to-end AI development:** experimentation, fine-tuning, retrieval, evaluation, back-end services, deployment and AI-powered applications
- 📚 **LLM and RAG systems:** embeddings, vector search, retrieval pipelines, context construction, evaluation and knowledge graphs
- 🤖 **Agentic AI:** tool-using agents, MCP, multi-step workflows, orchestration and automation
- ✅ **AI evaluation and reliability:** improving how AI systems reason, retrieve information, use tools and perform consistently
- ⚙️ **MLOps and AI infrastructure:** reproducible, scalable and production-ready AI workflows
- 🔬 **Scientific AI:** metadata extraction, data pipelines, provenance, data integrity and AI-ready scientific data

<br />

## ⚽ Soccer Analytics

I'm developing a strong interest in **soccer data science and sports analytics**. I've started exploring how machine learning, computer vision and data-driven match analysis can help us understand player and team performance. **AI FPL Manager**, below, applies machine learning to Premier League data.

<br />

## 📈 Project highlights

<table>
  <tr>
    <td align="center" width="25%">
      <h3>+474</h3>
      <sub>points in season replays</sub><br />
      <sub><b>5,274 vs 4,800</b> for a last-10-games average</sub>
    </td>
    <td align="center" width="25%">
      <h3>−7.6%</h3>
      <sub>player-points error</sub><br />
      <sub><b>RMSE 1.926 vs 2.084</b> for the same baseline</sub>
    </td>
    <td align="center" width="25%">
      <h3>1.002</h3>
      <sub>match-result log loss</sub><br />
      <sub>close to the <b>bookmakers' 1.000</b> (lower is better)</sub>
    </td>
    <td align="center" width="25%">
      <h3>160+</h3>
      <sub>backend tests</sub><br />
      <sub>plus a check that <b>no future data</b> leaks into the models</sub>
    </td>
  </tr>
</table>

<div align="center"><sub>All from AI FPL Manager, tested on past gameweeks from 2024-25 to December 2026.</sub></div>

<br />

## 🧠 What I'm building

### `01` — AI FPL Manager &nbsp;<sub><code>private · in development</code></sub>

A **decision assistant for Fantasy Premier League**. It plans transfers, captain, line-up and bench six gameweeks ahead, and shows the evidence.

- **Prediction:** team attack and defence ratings for match goals, and boosted trees for player minutes, turned into a chance of each points total
- **Optimisation:** a mixed-integer program finds the best plan within the FPL rules
- **Explanation:** Claude explains the plan in plain English but cannot change it
- **Honest testing:** each past gameweek is predicted only from matches that kicked off before it
- **Stack** &nbsp;·&nbsp; Python · FastAPI · scikit-learn · PuLP / HiGHS · DuckDB · Next.js · TypeScript · Claude API

### `02` — [Purplexity](https://github.com/sumankumar77/Purplexity) &nbsp;<sub><code>public</code></sub>

An **AI search assistant** that answers from live web results, with numbered citations.

- **Streaming answers** as they are generated, followed by three suggested questions
- **Conversation memory** in SQLite, so follow-up questions keep their context
- **Grounded answers:** Tavily finds the sources and Gemini writes from them
- **Stack** &nbsp;·&nbsp; Python · FastAPI · Gemini · Tavily · SQLite · React · TypeScript · Tailwind CSS

### `03` — [Tweetapp](https://github.com/sumankumar77/Tweetapp) &nbsp;<sub><code>public</code></sub>

A **Twitter-style social app** with server-rendered pages and a REST API.

- **Posts:** write, reply, like, retweet and delete
- **Profiles:** follow people, and upload a profile picture and cover photo
- **Accounts:** session login, with passwords hashed by bcrypt
- **Stack** &nbsp;·&nbsp; Node.js · Express · MongoDB · Mongoose · Pug · Bootstrap

### `04` — File Analyzer CLI &nbsp;<sub><code>private · complete</code></sub>

A **command-line tool** that counts words and finds the top keywords in text and Markdown files, then writes a JSON report.

- **No runtime dependencies:** only the Python standard library
- **Handles bad input:** skips unreadable files with a warning and reports it in the exit code
- **Stack** &nbsp;·&nbsp; Python · dataclasses · type hints · pytest · uv

<br />

## 📍 Now

```yaml
research:    AI for scientific data · NHMFL
education:   Information Technology · Florida State University
building:    AI FPL Manager
exploring:   World Models ( Open & Frontier) · Agentic Architectures 
             Computer Vision · Inference · Soccer Analytics 
             LLM Evals · LLMOps 
open-to:     AI/ML Engineering · Data Scientist ( Soccer ) · Soccer Analytics
             Applied AI · AI Research Engineering
```

<br />

## 🛠 Tech I work with

<div align="center">

<img src="https://skillicons.dev/icons?i=py,fastapi,sklearn,ts,js,react,nextjs,tailwind,nodejs,express,java,docker,kubernetes,azure,aws,githubactions,redis,postgres,mongodb,sqlite,git,github&theme=dark&perline=11" alt="Technology icons" />

</div>

<br />

<table>
  <tr>
    <td valign="top" width="50%">
      <h3>🤖 AI / Machine learning</h3>
      <ul>
        <li><b>LLMs</b> &middot; Claude API · Gemini API · fine-tuning</li>
        <li><b>Agents</b> &middot; MCP · tool use · orchestration</li>
        <li><b>ML</b> &middot; scikit-learn · NumPy</li>
        <li><b>Optimisation</b> &middot; PuLP · HiGHS</li>
        <li><b>RAG</b> &middot; embeddings · vector databases · knowledge graphs · Tavily</li>
        <li><b>Evals</b> &middot; backtesting · baseline comparison · data-leak checks</li>
      </ul>
    </td>
    <td valign="top" width="50%">
      <h3>🌐 Back end</h3>
      <ul>
        <li><b>Languages</b> &middot; Python · JavaScript · Java · SQL · C · C++</li>
        <li><b>Python</b> &middot; FastAPI · Pydantic · Flask · Django</li>
        <li><b>Node</b> &middot; Node.js · Express</li>
        <li><b>Testing</b> &middot; pytest · Ruff · mypy</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <h3>🎨 Front end</h3>
      <ul>
        <li><b>Languages</b> &middot; TypeScript · JavaScript · HTML · CSS</li>
        <li><b>Frameworks</b> &middot; React · Next.js · Redux</li>
        <li><b>Styling</b> &middot; Tailwind CSS · shadcn/ui · Bootstrap</li>
        <li><b>Tooling</b> &middot; Vite · ESLint · Prettier</li>
      </ul>
    </td>
    <td valign="top">
      <h3>☁️ Data / MLOps / SAP</h3>
      <ul>
        <li><b>Databases</b> &middot; PostgreSQL · MySQL · MongoDB · Oracle · SQL Server</li>
        <li><b>Local and cache</b> &middot; DuckDB · SQLite · Redis</li>
        <li><b>Cloud</b> &middot; Azure · AWS</li>
        <li><b>MLOps</b> &middot; MLflow · Docker · Kubernetes · GitHub Actions · Jenkins</li>
        <li><b>SAP</b> &middot; ABAP · SAPscript · SmartForms</li>
      </ul>
    </td>
  </tr>
</table>

<br />

## 📊 GitHub

<div align="center">
  <img src="https://streak-stats.demolab.com?user=sumankumar77&v=2&hide_border=true&background=0d1117&stroke=2563EB&ring=60A5FA&fire=2DD4BF&currStreakLabel=60A5FA&currStreakNum=ffffff&dates=cbd5e1&sideNums=ffffff&sideLabels=60A5FA" alt="GitHub streak" height="170" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=sumankumar77&layout=compact&hide_border=true&title_color=60A5FA&text_color=cbd5e1&bg_color=0d1117&langs_count=6&exclude_repo=debian-code" alt="Top languages" height="170" />
</div>

<br />

## 🤝 Let's connect

I'm **open to full-time roles** in AI/ML Engineering, Applied AI, AI Research Engineering, Data Scientist ( Soccer ), Sports Analytics.

I'm always happy to talk about agentic AI, RAG architectures, LLM systems, AI infrastructure, LLMOps, soccer analytics or AI in sports.

→ **[LinkedIn](https://www.linkedin.com/in/suman-kumar-kalluru/)** &nbsp;·&nbsp; **[Email](mailto:kallurusuman99@gmail.com)**

<br />

## ⚡ Off the keyboard

> Huge fan of Naruto and One Piece.

<!-- FOOTER -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7C3AED,50:2563EB,100:0F766E&height=120&section=footer" alt="" width="100%" />
