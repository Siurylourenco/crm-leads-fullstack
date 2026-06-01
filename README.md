# Mini-CRM de Leads (Full Stack)

Este sistema é uma solução completa para a gestão de leads, permitindo o cadastro, visualização e acompanhamento de status de potenciais clientes. 
Foi desenvolvido para demonstrar a integração entre um back-end robusto em Python e um front-end dinâmico em React.

## 🧠 Arquitetura do Sistema
O sistema utiliza uma arquitetura baseada em API RESTful, onde o front-end consome os endpoints criados 
em FastAPI para realizar operações de leitura e escrita diretamente no banco de dados MySQL.

## 🚀 Tecnologias Utilizadas
- **Back-end:** Python, FastAPI, MySQL
- **Front-end:** React, Vite, Tailwind CSS
- **Banco de Dados:** MySQL (XAMPP)

## 🛠 Como rodar o projeto
1. Clone este repositório.
2. **Back-end:**
   - Navegue até a pasta raiz e instale as dependências: `pip install -r requirements.txt`
   - Configure o banco de dados `minicrm_db` no seu XAMPP importando a estrutura necessária.
   - Inicie a API: `uvicorn main:app --reload`
3. **Front-end:**
   - Navegue até a pasta `frontend`.
   - Instale as dependências: `npm install`
   - Inicie o projeto: `npm run dev`

## ⚙️ Funcionalidades
- [x] Cadastro de novos leads via API.
- [x] Listagem de leads em tempo real.
- [x] Atualização de status de atendimento (PUT).
- [x] Integração total entre banco de dados e interface.

## 🚀 Próximos Passos (Roadmap)
- [ ] Implementar autenticação de usuários com JWT.
- [ ] Adicionar dashboard com gráficos de conversão.
- [ ] Integração com serviço de notificações via Telegram.

---
*Desenvolvido por Siury Lourenço | Projeto de Portfólio - 2026*
