# Shared by the click tests: the page may be the live root or the staging copy (/preview/). Chooses the right banner/title/noindex checks from the URL.
def is_staging(url): return '/preview' in url
async def mode_checks(pg, url):
    """Returns [(name, ok, info)] for banner, title, noindex and favicon."""
    out = []
    banner = await pg.locator('.gd-preview-banner').count()
    title = await pg.title()
    noindex = await pg.locator('meta[name="robots"][content*="noindex"]').count()
    icon = await pg.locator('link[rel="icon"]').count()
    if is_staging(url):
        txt = await pg.inner_text('.gd-preview-banner') if banner else ''
        out.append(('staging: banner says it is the staging copy', banner == 1 and 'Staging copy' in txt and 'live' in txt, txt[:120]))
        out.append(('staging: title marked STAGING and noindex present', title.startswith('STAGING') and noindex == 1, title))
    else:
        out.append(('live: no preview/staging banner', banner == 0, banner))
        out.append(('live: title is the plain site title and no noindex tag', title == 'Theology Timeline Studio – Chronological Bible Study' and noindex == 0, title))
    out.append(('favicon link present', icon >= 1, icon))  # staging links /favicon.ico, /favicon.svg and /favicon-32.png (2026-12-10)
    return out
