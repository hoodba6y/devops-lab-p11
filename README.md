# DevOps Lab 11 — CI/CD и GitOps (GitHub Actions + Docker Hub + Minikube + ArgoCD)

![CI](https://github.com/hoodba6y/devops-lab-p11/actions/workflows/cicd.yml/badge.svg?branch=dev)
![Release](https://github.com/hoodba6y/devops-lab-p11/actions/workflows/release.yml/badge.svg?branch=main)

## Архитектура

Стенд реализует полный цикл **CI/CD и GitOps** для Python HTTP-сервиса:

1. **CI (`dev` / Pull Request → `main`)** — `.github/workflows/cicd.yml`:
   - `lint`: статический анализ `pylint` (`server/application.py`);
   - `unit-tests`: модульные тесты `pytest` (`server/test_application.py`);
   - `build-test`: сборка Docker-образа из `./server/dockerfile`, запуск контейнера и проверка ответа `http://127.0.0.1:8000`.
2. **CD (`main` → Docker Hub + `release`)** — `.github/workflows/release.yml`:
   - `push_to_registry`: мультиархитектурная сборка (`linux/amd64`, `linux/arm64`) и публикация образа `hoodba6y/devops-psu:latest` на Docker Hub;
   - `touch-k8s-manifest`: обновление метки `release-date` в `server-k8s-manifests/devops-psu.yml` и форс-пуш в ветку `release`.
3. **GitOps (ArgoCD + Minikube)**:
   - ArgoCD Application `devops-psu` отслеживает ветку `release`, каталог `server-k8s-manifests` и автоматически синхронизирует `Deployment` и `Service` в namespace `devops-psu` (включены `automated.prune`, `automated.selfHeal`, `CreateNamespace=true`).

## Ветки

- `dev` — ветка разработки (запускает `LINT-TEST-BUILD-CHECK`).
- `main` — защищённая основная ветка (изменения только через Pull Request; пуш запускает `Publish Docker image`).
- `release` — релизная ветка манифестов Kubernetes для ArgoCD (обновляется автоматически из `release.yml`).

## Эндпоинты

- Приложение в Minikube (через проброс VirtualBox NAT): `http://127.0.0.1:12345`
- Web UI ArgoCD (через проброс VirtualBox NAT): `https://127.0.0.1:55055`
- Образ на Docker Hub: `hoodba6y/devops-psu:latest`
