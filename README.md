# projeto-backend-fpf
# 🚀 API REST - Cadastro e Vendas

Projeto backend desenvolvido durante o curso de Desenvolvimento de Software da FPF Tech, utilizando Django e Django REST Framework para construção de uma API de gerenciamento de clientes, produtos, funcionários e vendas.

## 🎯 Objetivo
Aplicar conceitos de:
- Programação orientada a objetos
- Arquitetura de APIs REST
- Serialização de dados
- Filtros e consultas
- Autenticação de usuários
- Integração com banco de dados PostgreSQL

---

## 🛠 Tecnologias utilizadas
- Python  
- Django  
- Django REST Framework  
- Django Filters  
- PostgreSQL

---

## 📦 Funcionalidades da API

### 👤 Clientes
- Cadastro de clientes  
- Consulta por id  
- Busca por nome, CPF e RG  
- Atualização de dados  
- Remoção  

### 📦 Produtos
- Cadastro de produtos  
- Controle de quantidade em estoque  
- Busca por descrição  

### 👨‍💼 Funcionários
- Cadastro de funcionários  
- Consulta por matrícula ou nome  

### 💰 Vendas
- Registro de venda relacionando:
  - cliente  
  - produto  
  - funcionário  
- Consulta utilizando filtros por nome ou id das entidades

---

## 🔐 Autenticação
Os endpoints utilizam permissão de usuário autenticado.

---

## ▶️ Como executar o projeto

### 1️⃣ Criar ambiente virtual
```bash
python -m venv venv
2️⃣ Ativar ambiente

Windows:
venv\Scripts\activate
Linux/Mac:
source venv/bin/activate

### 3️⃣ Instalar dependências
pip install django djangorestframework django-filter psycopg2

### 4️⃣ Configurar banco
O projeto utiliza PostgreSQL.
Atualize usuário e senha no arquivo settings.py se necessário.

### 5️⃣ Rodar migrações
python manage.py migrate

### 6️⃣ Criar superusuário
python manage.py createsuperuser

### 7️⃣ Executar servidor
python manage.py runserver

## 🌐 Rotas principais
/admin/ → painel administrativo
Endpoints da aplicação disponíveis na raiz /
