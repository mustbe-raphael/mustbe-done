# ✅ Must be done

🇺🇸 English | 🇧🇷 [Português](README.pt-BR.md)

A simple terminal-based task manager built with pure Python, storing tasks in JSON.

> 🚧 **Work in progress** — this is my first personal backend project, built step by step as I study.

---

## 📌 About

**Must be done** lets you manage a to-do list right from the terminal: add tasks, list them, mark them as done and remove them. Tasks are saved to a local JSON file, so they persist between runs.

The project is inspired by the [Task Tracker](https://roadmap.sh/projects/task-tracker) challenge from roadmap.sh, and it's being developed in versions — starting simple and growing as I learn.

## 🗺️ Roadmap

**Version 1 — Interactive menu** *(in progress)*
- [x] Menu with input validation
- [x] Load and save tasks in JSON (creates the file automatically)
- [x] Add a task
- [x] List tasks
- [x] Mark a task as done
- [ ] Remove a task

**Version 2 — CLI**
- [ ] Replace the menu with terminal commands (`add`, `list`, `mark-done`...)
- [ ] `in-progress` status and `createdAt` / `updatedAt` timestamps

**Version 3 — Polish**
- [ ] Full error handling
- [ ] Refactor using Object-Oriented Programming

## 🛠️ Tech

- **Python 3** — standard library only, no external packages
- **JSON** for data storage
- **Git & GitHub** for version control

## 📂 Project structure

```
mustbe-done/
├── lib/
│   ├── arquivos/      # loading and saving tasks (JSON)
│   └── interface/     # menu and terminal display
└── system.py          # main program
```

## ▶️ How to run

```bash
git clone https://github.com/mustbe-raphael/mustbe-done.git
cd mustbe-done
python system.py
```

No installation needed — just Python 3.

## 👨‍💻 Author

**Raphael Santos** — Software Engineering student

[LinkedIn](https://www.linkedin.com/in/raphael-santos-dev/) · [GitHub](https://github.com/mustbe-raphael)
