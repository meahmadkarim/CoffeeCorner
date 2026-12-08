# Coffee Corner architecture

Each public PHP page handles a browser request and renders HTML. The document root is `public/`. Database credentials, schema files and shared PHP helpers live outside it.

```mermaid
flowchart LR
    Browser -->|GET or POST| Page[Public PHP page]
    Page --> Session[PHP session]
    Page --> App[Shared validation and pricing]
    Page -->|Prepared PDO query| DB[(MySQL or MariaDB)]
    Page --> View[Shared header, cards and footer]
    View -->|HTML| Browser
```

## Identity and configuration

The database connection reads the example configuration and overlays the ignored local file. Registration stores a password hash and creates a customer account. Sign-in verifies the password, rotates the session identifier and issues a fresh CSRF token. Protected routes require a session user ID. Staff routes also check the stored role. Customer activity queries include the owner ID. Logout destroys the server session and expires its cookie.

## From catalogue to receipt

1. Home and Menu read available drinks and render the same card template. Menu combines the category and name filters on the server. CSS determines the column count. JavaScript enables the flip, and the details link remains usable without scripts.
2. The drink page presents the available choices. The review route validates them, calculates the unit price and quantity total, and records a session-bound draft for a signed-in customer.
3. Confirmation rechecks the pickup slot and locks the catalogue item in a transaction. The server checks availability, price and loyalty credit before recording the order. A unique request key prevents a repeated confirmation from producing a second receipt.
4. Staff move the order through preparation, ready and collected. Receipts retain the purchased item name and price. Token balances use the stored rewards and redemptions, so later catalogue changes do not alter a receipt.

## Tables and events

```mermaid
erDiagram
    USERS ||--o{ ORDERS : places
    MENU_ITEMS ||--o{ ORDERS : identifies
    USERS ||--o{ RESERVATIONS : makes
    CAFE_TABLES ||--o{ RESERVATIONS : hosts
    EVENTS_EVENT ||--o{ EVENTS_RSVP : admits
```

A reservation associates a customer with one table and one start time. The application checks the chosen time and party size, and the unique table/time key handles competing requests. Cancelling a future booking releases the slot.

Event RSVPs use the guest’s name and email. The signup transaction locks the published event, checks capacity and records one seat per email. Staff enter event times in Bishkek time, and the database stores event start times in UTC.

## Browser behavior

The responsive stylesheet controls the navigation, card grid, forms and reservation floor plan. On narrow screens the header scrolls with the page. The menu video, poster and drink photographs are local assets. The hero uses the poster when reduced motion is requested, and the playback control reflects the video state. CSS and JavaScript enhance a server-rendered page, so filtering, navigation and form submission still work without JavaScript.

See the [testing guide](TESTING.md) for checks of these flows and the [implementation report](docs/report.md) for the course demonstration.
