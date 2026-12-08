"""Browser regression checks against a running Coffee Corner installation."""
import os
import sys

from playwright.sync_api import expect, sync_playwright

base = sys.argv[1].rstrip('/')
engine = sys.argv[2] if len(sys.argv) > 2 else 'chrome'
widths = (320, 360, 375, 390, 414, 430, 768, 820, 1024, 1280, 1366, 1440, 1920, 2560)


def check_layout(page):
    for width, height in [*((w, 844) for w in widths), (844, 390), (1024, 768)]:
        page.set_viewport_size({'width': width, 'height': height})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), (page.url, width, height)
    expect(page.locator('h1')).to_have_count(1)


with sync_playwright() as playwright:
    if engine in ('chrome', 'msedge'):
        browser = playwright.chromium.launch(channel=engine)
    else:
        browser = getattr(playwright, engine).launch()
    page = browser.new_page(has_touch=True, reduced_motion='reduce')
    errors = []
    page.on('pageerror', lambda exc: errors.append(str(exc)))
    page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error' else None)
    for route in ('index.php', 'menu.php', 'drink.php?id=1', 'events.php', 'login.php', 'register.php'):
        assert page.goto(f'{base}/{route}').ok, route
        check_layout(page)

    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{base}/menu.php?category=Tea&q=Matcha')
    expect(page.locator('.drink-card')).to_have_count(1)
    expect(page.locator('.menu-motion')).to_be_hidden()
    assert not page.locator('video').evaluate('v => v.currentSrc')
    card = page.locator('.drink-card')
    toggle = card.locator('.flip-toggle')
    toggle.focus()
    page.keyboard.press('Enter')
    expect(toggle).to_have_attribute('aria-expanded', 'true')
    page.keyboard.press('Escape')
    expect(toggle).to_have_attribute('aria-expanded', 'false')
    card.tap()
    expect(toggle).to_have_attribute('aria-expanded', 'true')
    card.get_by_role('link', name='Customize drink').tap()
    expect(page.locator('h1')).to_have_text('Matcha Latte')
    page.get_by_role('button', name='Preview price').click()
    check_layout(page)

    if os.environ.get('COFFEE_TEST_STAFF_EMAIL'):
        page.goto(f'{base}/login.php')
        page.get_by_label('Email').fill(os.environ['COFFEE_TEST_STAFF_EMAIL'])
        page.get_by_label('Password', exact=True).fill(os.environ['COFFEE_TEST_STAFF_PASSWORD'])
        page.get_by_role('button', name='Sign in').click()
        expect(page).to_have_url(f'{base}/staff.php')
        for route in ('staff.php', 'manage-menu.php', 'manage-events.php', 'reserve.php', 'activity.php'):
            assert page.goto(f'{base}/{route}').ok, route
            check_layout(page)
        page.get_by_role('button', name='Sign out').click()
        expect(page).to_have_url(f'{base}/index.php')
        page.goto(f'{base}/activity.php')
        expect(page).to_have_url(f'{base}/login.php')
        print('PASS authenticated pages, sign-in and sign-out')
    assert not errors, errors
    browser.close()
    print(f'PASS {engine}: responsive pages, keyboard and touch cards, reduced motion and price preview')
