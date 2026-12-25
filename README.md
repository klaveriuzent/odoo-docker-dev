# Odoo development environment

Odoo 18, 19, and 20 side by side with Docker Compose, for building and testing custom modules on each version.

| Version | URL | Database | Your modules |
| --- | --- | --- | --- |
| 18 | http://localhost:8018 | `odoo18` | `18/addons/` |
| 19 | http://localhost:8019 | `odoo19` | `19/addons/` |
| 20 | http://localhost:8020 | `odoo20` | `20/addons/` |

All versions share one PostgreSQL 16 server, but each has its own database and file storage. You can run one version or all three.

## Your operating system

| System | What to know |
| --- | --- |
| Linux | Works with Docker Engine and the Compose plugin. |
| macOS | Works with Docker Desktop. The images support both Apple silicon and Intel. |
| Windows | Use Docker Desktop with WSL 2, and run the commands in a WSL terminal. Clone into your WSL home folder, not under `/mnt/c`, where files are slower and automatic reload may miss changes. |

## Setup

You need Docker with Compose 2.23.1 or later. The examples use version 19. For another version, change `19` to `18` or `20`.

1. Clone the repository and create your settings file:

   ```bash
   git clone https://github.com/klaveriuzent/odoo-docker-dev.git
   cd odoo-docker-dev
   cp .env.example .env
   ```

2. Change both passwords in `.env`.

3. Create the database. This is needed once per version:

   ```bash
   docker compose run --rm odoo19 -i base --stop-after-init
   ```

4. Start Odoo:

   ```bash
   docker compose up -d odoo19
   ```

Open http://localhost:8019 and sign in with `admin` / `admin`.

## Example module

`dev_notes` is a small notes app included for each version. It has a model, list and form views, access rules, and tests. Use it to check your setup or as a starting point:

```bash
docker compose run --rm odoo19 -i dev_notes --stop-after-init
docker compose restart odoo19
```

Users see only their own notes, and administrators see all of them. The code is the same in every version except for access rules:

| Version | Access rules |
| --- | --- |
| 18 and 19 | `ir.model.access.csv` for permissions and an `ir.rule` XML file for record rules |
| 20 | One `ir.access.csv` file, because Odoo 20 combines both in `ir.access` |

## Work on a module

Create one in `19/addons/`:

```bash
docker compose run --rm --no-deps --user "$(id -u)" -v ./19/addons:/work \
  --entrypoint odoo odoo19 scaffold my_module /work
```

Install it, then restart Odoo:

```bash
docker compose run --rm odoo19 -i my_module --stop-after-init
docker compose restart odoo19
```

Python and XML view changes load automatically. After changing fields, security rules, or data files, update the module:

```bash
docker compose run --rm odoo19 -u my_module --stop-after-init
docker compose restart odoo19
```

## Run tests

Tests use a separate database, so your development data stays clean:

```bash
docker compose run --rm odoo19 -d test19 -i my_module --test-tags /my_module --stop-after-init
```

To start again with an empty test database:

```bash
docker compose exec db dropdb -U odoo --if-exists test19
```

## Other commands

| Command | What it does |
| --- | --- |
| `docker compose logs -f odoo19` | Follow the log |
| `docker compose exec db psql -U odoo odoo19` | Open the database |
| `docker compose exec odoo19 sh -c 'odoo shell -d odoo19 --no-http --db_host "$HOST" --db_user "$USER" --db_password "$PASSWORD"'` | Open a Python shell |
| `docker compose down` | Stop everything and keep the data |
| `docker compose down -v` | Stop everything and **delete all databases and files** |

## Notes

- This setup is for development only. The ports are open to your own computer, not to the network.
- The database manager page is turned off. Use the commands above instead.
- The image versions are fixed in `docker-compose.yml`, so everyone gets the same build. Change the date in the tag to update.
- `DB_PASSWORD` is only applied when the database is first created. To change it later, delete the data with `docker compose down -v` first.
