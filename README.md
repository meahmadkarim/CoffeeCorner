# Coffee Corner

![PHP](https://img.shields.io/badge/PHP-8.1%2B-555b84) ![Database](https://img.shields.io/badge/SQL-MySQL%20%7C%20MariaDB-36667c) ![Frontend](https://img.shields.io/badge/Frontend-HTML%20%C2%B7%20CSS%20%C2%B7%20JavaScript-765040) [![Backend smoke tests](https://github.com/meahmadkarim/CoffeeCorner/actions/workflows/backend.yml/badge.svg)](https://github.com/meahmadkarim/CoffeeCorner/actions/workflows/backend.yml)

Coffee Corner is a full-stack café application developed for a university project in Naryn, Kyrgyzstan. A visitor can browse the menu and price a customized drink. Customers can then sign in to order pickup or reserve a table, and staff can follow the same order from preparation to collection. Prices are in Kyrgyz som (KGS), payment is due at pickup, and the café runs on Bishkek time.

Browse the menu, filter drinks and price a custom order in the [live Vercel preview](https://coffeecorner-kg.vercel.app/index.html). For customer accounts, pickup orders, reservations, event registration and staff tools, follow the [PHP and database installation instructions](#run-the-full-application).

![Menu with the latte banner, category filters, search and drink cards](docs/screenshots/menu.webp)

## What you can do

- **Explore the menu.** Search by drink name, filter coffee or tea, and flip a card using a mouse, keyboard or touch. Steam rises above the cup in the menu banner. A pause button and reduced-motion poster give visitors control over playback.
- **Order pickup.** Customize size, milk, syrup, temperature, sugar, espresso and topping for one to five cups. Review the calculated price, choose immediate or scheduled pickup, and track the order in My activity.
- **Use loyalty rewards.** Each collected cup earns 10, 20 or 25 tokens according to size. Customers can redeem 50 tokens for 50 KGS off and recover redeemed tokens when cancelling an eligible order.
- **Book a table or event.** Customers choose a table for one to six people for an hour, from 09:00 through 17:00. Event guests can reserve a seat by name and email while capacity remains.
- **Operate the café.** Staff manage the drink catalogue, advance the pickup queue, check reservations by day, publish events and review guest lists.

![An open Americano card beside the photographic Cappuccino and Caramel Macchiato cards](docs/screenshots/menu-card.webp)

Browse more screens, including [Home](docs/screenshots/index.webp) · [Mobile menu](docs/screenshots/mobile-menu.webp) · [Drink customization](docs/screenshots/drink.png) · [Sign-in](docs/screenshots/login.webp)

## Implementation

| Layer | Implementation |
| --- | --- |
| Presentation | PHP templates render HTML. A shared stylesheet handles responsive layouts and 3D transforms. Browser JavaScript adds card interaction, scroll entrances and media controls. |
| Application | PHP page controllers share session handling, input validation, pricing and PDO queries. The server calculates the amount due when the customer confirms an order. |
| Storage | MySQL or MariaDB with InnoDB tables, foreign keys and uniqueness constraints for accounts, order requests, table bookings and event signups. |
| Development and testing | PHP development server or Apache, optional PowerShell launcher, PHP smoke checks, Python HTTP acceptance tests, optional Playwright browser tests and GitHub Actions. |

GitHub counts the PHP templates as PHP. Their HTML is rendered on the server. The stylesheet, browser scripts and SQL schema are maintained in separate files.

See [Architecture](ARCHITECTURE.md) for the checkout lifecycle and database relationships.

## Run the full application

1. Install Git, PHP 8.1+ with PDO MySQL, and MySQL 8.0.16+ or MariaDB 10.4+. Start the database service. PHP needs a writable session directory. The application has no Composer or npm install step.
2. Clone this repository.

   ```sh
   git clone https://github.com/meahmadkarim/CoffeeCorner.git
   cd CoffeeCorner
   ```

3. From the project root, open the MySQL client as a database administrator. Create the database, import the seed catalogue and tables, and grant a local application account access. Replace the password placeholder before running the SQL.

   ```sql
   CREATE DATABASE coffee_corner CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   USE coffee_corner;
   SOURCE database/schema.sql;
   CREATE USER 'coffee_app'@'localhost' IDENTIFIED BY '<choose-a-local-password>';
   GRANT SELECT, INSERT, UPDATE, DELETE ON coffee_corner.* TO 'coffee_app'@'localhost';
   ```

4. Copy `config/database.example.php` to `config/database.local.php`. Set the chosen password and adjust the host or port in the DSN if needed. Git ignores this file.
5. Start PHP from the project root and open [the local homepage](http://127.0.0.1:18764/).

   ```sh
   php -S 127.0.0.1:18764 -t public
   ```

   On Windows, `./scripts/start-local.ps1` accepts a PHP executable via `-Php`. For Apache, use `public/` as the document root.
6. Under **Sign in**, select **Create an account**. To test the staff interface, register a separate local account, run the following in the database, then sign in again.

   ```sql
   UPDATE users SET role = 'staff' WHERE email = '<your-local-staff-email>';
   ```

A fresh installation uses only `database/schema.sql`. The other SQL files update earlier installations. The optional CLI command `php database/seed-customers.php` creates fictional local customers and prints their generated credentials once.

## Repository layout

```text
public/              PHP routes, CSS and browser JavaScript
  images/            Drink photos, menu video and poster
includes/            Shared layout, drink cards, pricing, sessions and queries
config/              Database configuration example
database/            Schema, incremental SQL updates and sample data
scripts/             Windows development-server launcher
tests/               HTTP, multi-user and browser tests
docs/                Screenshots and course implementation report
.github/workflows/   MariaDB integration checks and screenshot capture
```

## Verification

With the sample menu loaded and the local server running, run `php tests/smoke.php http://127.0.0.1:18764`. For registration, checkout, booking conflicts, event capacity and staff operations, run the multi-user tests against a disposable database. The [testing guide](TESTING.md) includes setup, commands and cross-browser checks.

## Maintainer and contributors

**Ahmad Karim** maintains this portfolio repository. His commits added the animated menu hero and interactive drink cards, improved keyboard navigation and account forms, and extended validation and regression coverage. [GitHub profile](https://github.com/meahmadkarim) · [Contribution history](https://github.com/meahmadkarim/CoffeeCorner/commits/main/?author=meahmadkarim)

Coffee Corner was developed collaboratively by Ahmad Karim, Maahnoor Rajan and Zulfiqar Ali for Web and Internet Technologies at UCA Naryn. This repository preserves the team’s commit history.

## License

This repository does not include a project license.
