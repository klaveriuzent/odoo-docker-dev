# Odoo development environment

Odoo 18, 19, and 20 side by side with Docker Compose, for building and testing custom modules on each version.

| Version | URL | Database | Your modules |
| --- | --- | --- | --- |
| 18 | http://odoo18.localhost:8018 | `odoo18` | `18/addons/` |
| 19 | http://odoo19.localhost:8019 | `odoo19` | `19/addons/` |
| 20 | http://odoo20.localhost:8020 | `odoo20` | `20/addons/` |

All versions share one PostgreSQL 16 server, but each has its own database and file storage. You can run one version or all three.

Use these addresses instead of plain `localhost`. Browsers share cookies between ports, so signing in to one version on `localhost` signs you out of the others.

## Your operating system

| System | What to know |
| --- | --- |
| Linux | Works with Docker Engine and the Compose plugin. |
| macOS | Works with Docker Desktop. The images support both Apple silicon and Intel. |
| Windows | Use Docker Desktop with WSL 2, and run the commands in a WSL terminal. Clone into your WSL home folder, not under `/mnt/c`, where files are slower and automatic reload may miss changes. |

## Setup

You need Docker with Compose 2.23.1 or later. The examples use version 19. For another version, change `19` to `18` or `20`.

```bash
git clone https://github.com/klaveriuzent/odoo-docker-dev.git
cd odoo-docker-dev
cp .env.example .env      # then change both passwords in .env
./dev 19 init             # creates the database, once per version
./dev 19 start
```

Open http://odoo19.localhost:8019 and sign in with `admin` / `admin`.

The database starts without demo data in every version. To include it, use `./dev 19 init --demo`.

## Daily work

| Command | What it does |
| --- | --- |
| `./dev 19 new my_module` | Create a module in `19/addons/` |
| `./dev 19 install my_module` | Install it |
| `./dev 19 update my_module` | Update it after changing fields, security, or data files |
| `./dev 19 test my_module` | Run its tests in a new, separate database |
| `./dev test-all my_module` | Run its tests on every version that has it |
| `./dev 19 debug` | Run in the terminal, for `breakpoint()` |
| `./dev 19 shell` | Open an Odoo Python shell |
| `./dev 19 psql` | Open the database |
| `./dev 19 logs` | Follow the log |
| `./dev stop` | Stop everything and keep the data |

Python and XML view changes load automatically. Run `./dev help` for all commands.

### Debugging

Put `breakpoint()` in your code and run `./dev 19 debug`. When Odoo reaches that line, the terminal opens a Python debugger. There is no time limit, so you can take as long as you need.

### Backups

```bash
./dev 19 backup before-upgrade
./dev 19 restore before-upgrade
```

A backup holds the database and the uploaded files, and is saved in `backups/`, which Git ignores. Restoring replaces the current database, so it asks first.

## Example module

`dev_notes` is a small notes app included for each version. It has a model, list and form views, access rules, and tests. Use it to check your setup or as a starting point:

```bash
./dev 19 install dev_notes
./dev test-all dev_notes
```

Users see only their own notes, and administrators see all of them. The code is the same in every version except for access rules:

| Version | Access rules |
| --- | --- |
| 18 and 19 | `ir.model.access.csv` for permissions and an `ir.rule` XML file for record rules |
| 20 | One `ir.access.csv` file, because Odoo 20 combines both in `ir.access` |

## Notes

- This setup is for development only. The ports are open to your own computer, not to the network.
- The database manager page is turned off. Use `./dev` instead.
- After changing `docker-compose.yml` or `ODOO_MASTER_PASSWORD`, run `./dev 19 restart`. A plain `docker compose up -d` can keep the old Odoo settings.
- The image versions are fixed in `docker-compose.yml`, so everyone gets the same build. Change the date in the tag to update.
- `DB_PASSWORD` is set when the database server is first created. To change it later, delete all data with `docker compose down -v` first.
