# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

TaesCompany is a simple static PHP/HTML website (originally a NetBeans IDE project targeting PHP 5.4). The `.php` files contain only plain HTML — no server-side PHP logic, no database, and no external dependencies.

### Running the dev server

```bash
php -S 0.0.0.0:8000 -t /workspace
```

All pages are then available at `http://localhost:8000/`. Key routes:

- `/index.php` — Homepage
- `/PaginaInicial.php` — Alternate homepage
- `/Produtos/Produtos.php` — Products page
- `/Desenvolvedores/Integrantes.php` — Developers page
- `/Pasta/grupos.php` — Groups page
- `/tarefadedesenvolavimento.html` — Development task page

### Notes

- There are no package managers (`composer.json`, `package.json`, etc.), no build tools, no test suites, and no linting configuration in this project.
- The project has no external dependencies — only PHP CLI is required.
- PHP 8.x works fine despite the project originally targeting PHP 5.4.
- Static assets (`logo.png`, `imagem001.jpg`, `Produtos/UDK.jpg`) are served directly by the PHP built-in server.
