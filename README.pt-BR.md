# ✅ Must be done

🇺🇸 [English](README.md) | 🇧🇷 Português

Um gerenciador de tarefas simples para terminal, feito em Python puro, com armazenamento em JSON.

> 🚧 **Em desenvolvimento** — este é meu primeiro projeto pessoal de backend, construído passo a passo enquanto estudo.

---

## 📌 Sobre

O **Must be done** permite gerenciar uma lista de tarefas direto pelo terminal: adicionar tarefas, listá-las, marcá-las como concluídas e removê-las. As tarefas são salvas num arquivo JSON local, então continuam lá entre uma execução e outra.

O projeto é inspirado no desafio [Task Tracker](https://roadmap.sh/projects/task-tracker) do roadmap.sh e está sendo desenvolvido em versões — começando simples e crescendo conforme eu aprendo.

## 🗺️ Roadmap

**Versão 1 — Menu interativo** *(em andamento)*
- [x] Menu com validação de entrada
- [x] Carregar e salvar tarefas em JSON (cria o arquivo automaticamente)
- [ ] Adicionar tarefa
- [ ] Listar tarefas
- [ ] Marcar tarefa como concluída
- [ ] Remover tarefa

**Versão 2 — CLI**
- [ ] Trocar o menu por comandos no terminal (`add`, `list`, `mark-done`...)
- [ ] Status `in-progress` e datas `createdAt` / `updatedAt`

**Versão 3 — Acabamento**
- [ ] Tratamento completo de erros
- [ ] Refatoração com Programação Orientada a Objetos

## 🛠️ Tecnologias

- **Python 3** — somente a biblioteca padrão, sem pacotes externos
- **JSON** para armazenamento dos dados
- **Git e GitHub** para versionamento

## 📂 Estrutura do projeto

```
mustbe-done/
├── lib/
│   ├── arquivos/      # carregar e salvar tarefas (JSON)
│   └── interface/     # menu e exibição no terminal
└── system.py          # programa principal
```

## ▶️ Como executar

```bash
git clone https://github.com/mustbe-raphael/mustbe-done.git
cd mustbe-done
python system.py
```

Não precisa instalar nada — só ter o Python 3.

## 👨‍💻 Autor

**Raphael Santos** — Estudante de Engenharia de Software

[LinkedIn](https://www.linkedin.com/in/raphael-santos-dev/) · [GitHub](https://github.com/mustbe-raphael)
