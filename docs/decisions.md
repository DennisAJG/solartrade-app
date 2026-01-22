# Architectural & Technical Decisions

Este documento registra as principais decisões técnicas e arquiteturais
do projeto **Sistema de Compra e Venda de Energia Solar**.

O objetivo é garantir rastreabilidade, alinhamento técnico e facilitar
evoluções futuras do sistema.

---

## 1. Arquitetura do Software

### Decisão
Utilizar **Modular Monolith** no MVP.

### Justificativa
- Reduz complexidade inicial
- Evita overhead de microserviços no MVP
- Facilita observabilidade centralizada
- Totalmente compatível com Kubernetes, Helm e GitOps
- Permite evolução gradual para microserviços

### Estrutura
O sistema será organizado por módulos internos:
- auth
- marketplace
- simulation
- purchase
- payments

---

## 2. Padrão de API

### Decisão
API REST versionada.

### Justificativa
- Simplicidade
- Compatibilidade com ferramentas de observabilidade
- Facilidade de testes e automação

### Convenções
- Prefixo `/v1`
- JSON como formato padrão
- Códigos HTTP semânticos
- Erros padronizados

---

## 3. Autenticação e Autorização

### Decisão
Autenticação via **JWT (JSON Web Token)**.

### Justificativa
- Stateless
- Ideal para ambientes Kubernetes
- Escalável horizontalmente

### Autorização
- RBAC simples baseado em role no token
- Roles: buyer, seller, admin

---

## 4. Persistência de Dados

### Decisão
Banco de dados relacional (**PostgreSQL**).

### Justificativa
- Consistência transacional
- Modelo relacional adequado ao domínio
- Compatível com AWS RDS e GCP Cloud SQL

---

## 5. Observabilidade (Base)

### Decisão
Observabilidade planejada desde o MVP.

### Inclui
- Logs estruturados
- Health checks
- Métricas básicas
- Pronto para Prometheus e OpenTelemetry

---

## 6. Deploy e Infraestrutura

### Decisão
Deploy em Kubernetes usando Helm.

### Justificativa
- Padronização
- Escalabilidade
- Integração com ArgoCD (GitOps)

---

## 7. Controle de Código e Branching

### Decisão
Uso de **GitFlow**.

### Estrutura
- dev: desenvolvimento contínuo
- stg: homologação
- prod: produção

Branches auxiliares:
- feature/*
- fix/*
- hotfix/*

---

## 8. Segurança Básica

### Decisão
Segurança mínima obrigatória no MVP.

### Inclui
- Hash de senhas
- Validação de input
- Logs de ações críticas
- Secrets via variáveis de ambiente
