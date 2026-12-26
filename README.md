<div align="center">
  <img src="./assets/compose-up.svg" width="100%" alt="Animated terminal: docker compose starts containers named php, wordpress, nextjs and directus, an embedded-c container is still learning, then a container named serhii logs: Hi, I'm Serhii Mazur, a web developer. Building docker-env: many local sites, one HTTPS proxy." />

  <h1>Container <code>serhii</code> is up 🐳</h1>
  <p>I'm Serhii Mazur, a web developer. I ship <b>WordPress, Next.js and Directus</b> sites<br>and the Docker tooling that runs many of them on one machine.</p>
</div>

### `$ docker inspect serhii`

- 🧱 **Builds:** websites on WordPress / Bedrock, Next.js and Directus
- 🐳 **Runs:** [docker-env](https://github.com/SerhiiMazurBeetroot/docker-env): a terminal menu and a Web UI that give every local site its own containers behind one HTTPS proxy
- 🔌 **Learning:** embedded C on microcontrollers
- 💬 **Ask me about:** Docker for local development, WordPress / Bedrock, Directus

### `$ docker ps`

<!-- PS:START -->
| CONTAINER | IMAGE | STATUS | WHAT IT DOES |
| --- | --- | --- | --- |
| [docker-env](https://github.com/SerhiiMazurBeetroot/docker-env) | bash, Next.js | 🟢 Up · v3.0.0 | Local multi-site Docker environment, terminal menu + Web UI |
| [docker-env templates](https://github.com/SerhiiMazurBeetroot?tab=repositories&q=docker-env-template) | Dockerfile | 🟢 Up | One per stack: WordPress, Bedrock, Laravel, Next.js, Directus … |
| [directus-gu-logs](https://github.com/SerhiiMazurBeetroot/directus-gu-logs) | TypeScript | 🟢 Up | Directus extension |
| [docker-directus](https://github.com/SerhiiMazurBeetroot/docker-directus) | bash | 🟢 Up · v1.0.0 | Docker environment for Directus, Linux and macOS |
| [python-django-telegram](https://github.com/SerhiiMazurBeetroot/python-django-telegram) | Python | 🟢 Up | Django + PostgreSQL app working with the Telegram API |
| [wp-migrate-theme](https://github.com/SerhiiMazurBeetroot/wp-migrate-theme) | PHP | ⚪ Exited (0) 2023 | WordPress theme migration helper |
| [wp-migrate-gallery](https://github.com/SerhiiMazurBeetroot/wp-migrate-gallery) | PHP | ⚪ Exited (0) 2022 | Moves an existing gallery from an old WordPress site |
| [node-websocket-abiosgaming](https://github.com/SerhiiMazurBeetroot/node-websocket-abiosgaming) | Node.js | ⚪ Exited (0) 2022 | Relays the Abios esports push API to site visitors over WebSocket |
<!-- PS:END -->

### `$ docker ps --filter label=embedded`

<!-- PS-EMBEDDED:START -->
| CONTAINER | IMAGE | STATUS | WHAT IT DOES |
| --- | --- | --- | --- |
| [emb-datalogger-bootloader](https://github.com/SerhiiMazurBeetroot/emb-datalogger-bootloader) | C | 🟢 Up | Datalogger bootloader |
| [emb-diy-xr2206-generator](https://github.com/SerhiiMazurBeetroot/emb-diy-xr2206-generator) | — | 🟢 Up | Diy xr2206 generator |
| [emb-wireless_sensor_network](https://github.com/SerhiiMazurBeetroot/emb-wireless_sensor_network) | C | 🟢 Up | Wireless sensor network |
| [emb-diy-digital-clock](https://github.com/SerhiiMazurBeetroot/emb-diy-digital-clock) | — | 🟢 Up | Diy digital clock |
<!-- PS-EMBEDDED:END -->

### `$ docker logs serhii`

<!-- LOGS:START -->
```console
$ docker logs serhii --tail 6
serhii  | 2026-12-25 22:30  push     docker-env
serhii  | 2026-12-23 19:12  push     docker-env-template-nextjs
serhii  | 2026-12-22 16:29  push     docker-env-template-nodejs_api
serhii  | 2026-12-22 16:28  push     docker-env-template-bedrock
serhii  | 2026-12-22 16:23  push     docker-env-template-wordpress
serhii  | 2026-12-22 16:23  push     docker-env-template-laravel
```
<!-- LOGS:END -->

### `$ docker image ls`

![PHP](https://img.shields.io/badge/-PHP-777BB4?style=for-the-badge&logo=php&logoColor=white)
![JavaScript](https://img.shields.io/badge/-JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/-TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Bash](https://img.shields.io/badge/-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Python](https://img.shields.io/badge/-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C](https://img.shields.io/badge/-C-A8B9CC?style=for-the-badge&logo=c&logoColor=black)
<br>
![WordPress](https://img.shields.io/badge/-WordPress-21759B?style=for-the-badge&logo=wordpress&logoColor=white)
![Laravel](https://img.shields.io/badge/-Laravel-FF2D20?style=for-the-badge&logo=laravel&logoColor=white)
![Next.js](https://img.shields.io/badge/-Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![Node.js](https://img.shields.io/badge/-Node.js-5FA04E?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Directus](https://img.shields.io/badge/-Directus-6644FF?style=for-the-badge&logo=directus&logoColor=white)
<br>
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/-Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![MySQL](https://img.shields.io/badge/-MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Elasticsearch](https://img.shields.io/badge/-Elasticsearch-005571?style=for-the-badge&logo=elasticsearch&logoColor=white)

### `$ docker exec -it serhii sh`

[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/serhii-mazur/)

<details>
  <summary><code>$ docker stats serhii</code></summary>
  <br>
  <img height="165" alt="Serhii Mazur's GitHub stats: stars, commits, pull requests and issues" src="https://github-readme-stats.vercel.app/api?username=SerhiiMazurBeetroot&count_private=true&show_icons=true&theme=dracula&hide_border=true" />
  <br>
  <img height="165" alt="Serhii Mazur's most used languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=SerhiiMazurBeetroot&hide=html,css&langs_count=8&layout=compact&theme=dracula&hide_border=true" />
  <br><br>
  <a href="https://u8views.com/github/SerhiiMazurBeetroot"><img alt="Profile views per day, week, month and in total" src="https://u8views.com/api/v1/github/profiles/83086006/views/day-week-month-total-count.svg" /></a>
</details>

<div align="center">
  <br>
  <a href="https://github.com/SerhiiMazurBeetroot/SerhiiMazurBeetroot/actions/workflows/update-readme.yml"><img src="https://github.com/SerhiiMazurBeetroot/SerhiiMazurBeetroot/actions/workflows/update-readme.yml/badge.svg" alt="Update README workflow status" /></a>
  <br>
  <sub><code>restart: unless-stopped</code> · thanks for stopping by</sub>
</div>
