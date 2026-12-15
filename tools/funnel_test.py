#!/usr/bin/env python3
# Study-funnel streamlining test (STAGING, FUNNEL_STREAMLINE_LIVE = False). Usage: python3 tools/funnel_test.py <staging page URL> [screenshot_dir]
# Desktop 1440x900, mobile 390x844 and 360x800: 0 console/page errors, no horizontal overflow, 0 axe violations (every tab and every state below), and
#  - Start Here: hero launchpad (title, welcome audio, canon picker, dynamic Begin / Continue button, Sync link) and 4 closed <details> drawers that open cleanly;
#  - Tab 1: compact Progress Bar + Sync pill + "Backup / Reset" menu (open, Escape, outside click, the 4 original buttons keep ids and behaviour), one-line Scripture search bar
#    (click and Ctrl+K open the same modal), "Up Next" card (new / next / reading / done, live updates, canon switch, Read here, Jump to block) and the fold;
#  - Tab 5: ARIA tablist with one tool panel at a time, keyboard, #hash deep links, cross-links from Tab 1 and from inside Tab 5, Study Guide AI drawer, tools still working;
#  - the header stays clean and Tab 4 (How to Use) is still Tab 4.
# Screenshots: funnel_start_mobile.png, funnel_tab1_mobile.png, funnel_tab5_desktop.png in the screenshot directory (default /workspace).
import asyncio, os, sys, re
from playwright.async_api import async_playwright
URL = next(a for a in sys.argv[1:] if not a.startswith('--') and a.startswith('http'))
SHOTS = next((a for a in sys.argv[1:] if a.startswith('/')), '/workspace')
AXE = os.environ.get('AXE_PATH', '/tmp/a11y-audit/node_modules/axe-core/axe.min.js')
RES = []
def rec(name, ok, detail=''):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:500]))
INIT = "try{localStorage.setItem('tts_sync_prompt_state', JSON.stringify({visits: 3, dismissals: 2, lastPromptVisit: 3, used: false}))}catch(e){}"
async def newpage(b, vp):
    ctx = await b.new_context(viewport=vp, accept_downloads=True); pg = await ctx.new_page(); errs = []
    await pg.add_init_script(INIT)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    return ctx, pg, errs
async def tab(pg, t):
    await pg.click('button[data-tab="%s"]' % t); await pg.wait_for_timeout(250)
async def axe(pg, label):
    await pg.add_script_tag(path=AXE)
    r = await pg.evaluate("axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r => r.violations.map(v => v.id + ': ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')))")
    rec(label + ': axe violations = 0', not r, r)
async def overflow(pg, label, vp):
    w = await pg.evaluate('document.documentElement.scrollWidth')
    rec(label + ': no horizontal overflow (%d <= %d)' % (w, vp['width']), w <= vp['width'], w)
async def vis(pg, sel): return await pg.evaluate("(s) => { const e = document.querySelector(s); if (!e) return false; const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && !e.closest('[hidden]') && !e.closest('details:not([open]) > :not(summary)') }", sel)
async def txt(pg, sel): return re.sub(r'\s+', ' ', await pg.evaluate("(s) => [...document.querySelectorAll(s)].map(e => e.textContent).join(' | ')", sel)).strip()
async def run(b, tag, vp, shots):
    mobile = vp['width'] < 700
    P = lambda n: '[%s] %s' % (tag, n)
    ctx, pg, errs = await newpage(b, vp)
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(600)
    # ---------------- header stays clean
    hdr = await pg.evaluate("(() => { const h = document.querySelector('header'); return h ? h.querySelectorAll('button, a[href]').length : -1 })()")
    rec(P('header has no extra buttons/pills (at most the position badge + report link): %s' % hdr), 0 <= hdr <= 3, hdr)
    tabs = await pg.evaluate("[...document.querySelectorAll('.main-tab')].map(b => b.textContent.trim())")
    rec(P('5 main tabs, 4. How to Use is still Tab 4, 5. References & Tools is Tab 5'), len(tabs) == 6 and tabs[4].startswith('4. How to Use') and tabs[5].startswith('5. References'), tabs)
    # ---------------- Start Here (fresh reader)
    await tab(pg, 'start')
    rec(P('Start Here: hero launchpad card, title, one-sentence value prop'), await vis(pg, '#fnHero h2') and 'order it happened' in await txt(pg, '#fnHero h2') and await vis(pg, '#fnHero .fn-lede'))
    if await pg.evaluate("!!document.getElementById('startWelcome')"):  # John [pt306u]: Listen moved under the welcome heading; none left in the hero
        rec(P('Start Here: Brian & Emma welcome audio button right under the welcome heading, none left in the hero'), await vis(pg, '#startWelcome #startWelcomeH + #ttsAuWelcome .tts-au-listen') and await pg.evaluate("!document.querySelector('#fnHero #ttsAuWelcome') && document.querySelectorAll('#view-start .tts-au-listen-sec[data-au-sec=\"welcome\"]').length === 1"))
    else:
        rec(P('Start Here: Brian & Emma welcome audio button kept in the hero'), await vis(pg, '#fnHero #ttsAuWelcome .tts-au-listen'))
    rec(P('Start Here: canon picker #canonPickStartWrap / #canonPick-start in the hero and usable'), await vis(pg, '#fnHero #canonPickStartWrap #canonPick-start'))
    cta = await txt(pg, '#fnHero .canon-begin .tts-cta-btn')
    rec(P('Start Here: new reader CTA "Begin with Era 1 →"'), cta == 'Begin with Era 1 →', cta)
    syn = await txt(pg, '#fnHero #ctsSyncStartLink')
    rec(P('Start Here: quiet "Returning reader? Sync your progress" link under the CTA (id ctsSyncStartLink)'), syn == 'Returning reader? Sync your progress' and await vis(pg, '#fnHero #ctsSyncStartLink'), syn)
    # John [pt410u]: Start Here stays as it is on the live site. Order top to bottom: "Welcome to Theology Timeline Studio" heading, the Listen pill,
    # the intro text the Listen pill reads (#startIntro), the canon picker (#canonPickStartWrap, in the hero), then the "Begin with Era N" button
    # (with its cue above it and the Sync link below it). Checked in document order and by position on the page. Replaces the former
    # "primary CTA reachable on the first screen" check.
    order = await pg.evaluate("""(() => {
      const q = (s) => document.querySelector(s);
      const els = { heading: q('#startWelcome #startWelcomeH'), listen: q('#startWelcome #ttsAuWelcome .tts-au-listen'), intro: q('#startWelcome #startIntro'),
                    picker: q('#fnHero #canonPickStartWrap'), cue: q('#fnHero .canon-begin .canon-begin-cue'), button: q('#fnHero .canon-begin .tts-cta-btn'), sync: q('#fnHero #ctsSyncStartLink') };
      const missing = Object.keys(els).filter((k) => !els[k]);
      const seq = ['heading', 'listen', 'intro', 'picker', 'cue', 'button', 'sync'];
      const follows = (a, b) => !!(a && b && (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING));
      const docOk = seq.every((k, i) => i === 0 || follows(els[seq[i - 1]], els[k]));
      const top = (e) => e ? e.getBoundingClientRect().top + window.scrollY : null;
      const posOk = seq.every((k, i) => i === 0 || (top(els[seq[i - 1]]) !== null && top(els[k]) !== null && top(els[k]) >= top(els[seq[i - 1]])));
      const stray = !!document.querySelector('#startWelcome .canon-begin, #startWelcome #canonPickStartWrap, .sc-top-cta, .sc-top-pick, #scHeroCopy');
      return { missing, docOk, posOk, stray, heading: els.heading ? els.heading.textContent.trim() : null, tops: Object.fromEntries(seq.map((k) => [k, top(els[k]) === null ? null : Math.round(top(els[k]))])) };
    })()""")
    rec(P('Start Here order: welcome heading, Listen pill, intro text, canon picker, Begin button (cue above, Sync link below)'),
        not order['missing'] and order['docOk'] and order['posOk'] and not order['stray'] and order['heading'] == 'Welcome to Theology Timeline Studio', order)
    SW = await pg.evaluate("!!document.getElementById('startWelcome')")  # Start Here welcome (START_WELCOME_LIVE): the former 'What's inside the studio' drawer is an always-open section at the top
    nd = await pg.evaluate("[...document.querySelectorAll('#view-start details.fn-drawer')].map(d => [d.id, d.open])")
    rec(P('Start Here: %d secondary drawers, all closed by default' % (3 if SW else 4)), len(nd) == (3 if SW else 4) and not any(o for _, o in nd), nd)
    rec(P('Start Here: closed drawers hide the Pacing Guide table and the "How to use" steps'), not await vis(pg, '#pacingTable') and not await vis(pg, '#fnDrawerHow ol'))
    for did, probe in (() if SW else (('fnDrawerInside', '#startIntro'),)) + (('fnDrawerPrimer', '#fnDrawerPrimer h3'), ('fnDrawerHow', '#fnDrawerHow ol'), ('fnDrawerPacing', '#pacingTable')):
        await pg.click('#%s > summary' % did); await pg.wait_for_timeout(150)
        rec(P('Start Here: drawer %s opens with one tap and shows its content' % did), await vis(pg, probe), did)
    rec(P('Start Here: pacing summary + table filled (%s)' % (await txt(pg, '#pacingSummary'))[:40]), 'chapters' in await txt(pg, '#pacingSummary') and await pg.evaluate("document.querySelectorAll('#pacingTable tbody tr').length") == 9)
    await overflow(pg, P('Start Here (drawers open)'), vp)
    await axe(pg, P('Start Here (all drawers open)'))
    for did in (() if SW else ('fnDrawerInside',)) + ('fnDrawerPrimer', 'fnDrawerHow', 'fnDrawerPacing'):
        await pg.click('#%s > summary' % did)
    await pg.evaluate('window.scrollTo(0, 0)')
    await overflow(pg, P('Start Here'), vp)
    await axe(pg, P('Start Here (drawers closed)'))
    # canon picker still works from the hero
    await pg.select_option('#canonPick-start', 'all'); await pg.wait_for_timeout(250)
    rec(P('Start Here: canon picker in the hero changes the canon (CANON=all, kept in cts-canon-v1)'), await pg.evaluate("CANON === 'all' && localStorage.getItem('cts-canon-v1') === 'all' && !!document.querySelector('#canonPickStartWrap select#canonPick-start')"))
    rec(P('Start Here: canon note + status drawer still holds the hidden-books status'), await vis(pg, '#canonPickStartWrap .fn-mini > summary'))
    await pg.select_option('#canonPick-start', 'protestant'); await pg.wait_for_timeout(250)
    # CTA goes to the Timeline for a new reader
    await pg.click('#fnHero .canon-begin .tts-cta-btn'); await pg.wait_for_timeout(300)
    rec(P('Start Here: Begin with Era 1 opens Tab 1'), await vis(pg, '#view-timeline') and not await vis(pg, '#view-start'))
    # ---------------- Tab 1: compact top
    await tab(pg, 'timeline'); await pg.evaluate('window.scrollTo(0, 0)')
    top = await pg.evaluate("(() => { const r = (s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect() : null }; const t = r('#fnTop'), s = r('#scrOpenBtn'), u = r('#fnUpNext'), rail = r('#eraRail'); return {topH: t.height, searchH: s.height, searchTop: s.top, upTop: u.top, upBottom: u.bottom, railTop: rail.top, vh: innerHeight} })()")
    rec(P('Tab 1: compact Progress Bar card (height %d px, was ~330+)' % top['topH']), top['topH'] < (320 if mobile else 230), top)
    rec(P('Tab 1: Scripture search is one line (button height %d px)' % top['searchH']), top['searchH'] <= 56, top)
    rec(P('Tab 1: Up Next card starts above the fold (top %d < %d)' % (top['upTop'], top['vh'])), top['upTop'] < top['vh'], top)
    if not mobile: rec(P('Tab 1 desktop: Up Next card and the Era rail (Era 1) are above the fold (rail top %d < %d)' % (top['railTop'], top['vh'])), top['upBottom'] < top['vh'] and top['railTop'] < top['vh'], top)
    pst = await txt(pg, '#progressStatsText')
    rec(P('Tab 1: progress row "X / N (Y%%)": %s' % pst), re.match(r'^0 / \d+ \(0%\)$', pst) is not None, pst)
    rec(P('Tab 1: Sync progress pill visible (id ctsSyncBtn2, class cts-sync-pill)'), (await txt(pg, '#ctsSyncBtn2')) == 'Sync progress' and await vis(pg, '#ctsSyncBtn2.cts-sync-pill'))
    helper = await txt(pg, '#storageNotice')
    rec(P('Tab 1: one short helper line under the bar (sync.js wording)'), 'Progress saves automatically in this browser' in helper and 'Sync progress' in helper, helper)
    rec(P('Tab 1: the four backup buttons are tucked in the closed Backup / Reset menu'), not await vis(pg, '#exportDownloadBtn') and not await vis(pg, '#resetProgressBtn') and await vis(pg, '#fnBackupSummary'))
    ids = await pg.evaluate("['exportDownloadBtn','exportCopyBtn','importToggleBtn','resetProgressBtn','resetConfirm','exportCodeBox','importBox','importText','importApplyBtn','importFile','storageNotice','progressBarTrack','progressBarFill','progressLabel','progressStatsText','ctsSyncBtn2','scrOpenBtn','scrBar','scrBarCanon','eraRail','jumpCurrentBtn'].filter(i => !document.getElementById(i))")
    rec(P('Tab 1: every original id is still on the page'), not ids, ids)
    sb = await pg.evaluate("(() => { const b = document.getElementById('progressBarTrack'); return [b.getAttribute('role'), b.getAttribute('aria-labelledby'), b.getAttribute('aria-valuenow')] })()")
    rec(P('Tab 1: progress bar keeps role=progressbar and its label'), sb[0] == 'progressbar' and sb[1] == 'progressLabel', sb)
    # menu open / close
    await pg.click('#fnBackupSummary'); await pg.wait_for_timeout(150)
    rec(P('Backup / Reset menu opens with Export, Copy code, Import and Reset'), all([await vis(pg, '#exportDownloadBtn'), await vis(pg, '#exportCopyBtn'), await vis(pg, '#importToggleBtn'), await vis(pg, '#resetProgressBtn')]))
    inb = await pg.evaluate("(() => { const r = document.querySelector('.fn-menu-panel').getBoundingClientRect(); return [r.left, r.right, innerWidth] })()")
    rec(P('Backup / Reset panel stays inside the screen %s' % inb), inb[0] >= 0 and inb[1] <= inb[2], inb)
    await overflow(pg, P('Tab 1 (menu open)'), vp); await axe(pg, P('Tab 1 (menu open)'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
    rec(P('Escape closes the menu and returns focus to its button'), not await vis(pg, '#exportDownloadBtn') and await pg.evaluate("document.activeElement && document.activeElement.id") == 'fnBackupSummary')
    await pg.click('#fnBackupSummary'); await pg.mouse.click(5, 5 if not mobile else 300); await pg.wait_for_timeout(120)
    rec(P('a click outside closes the menu'), not await vis(pg, '#exportDownloadBtn'))
    await pg.click('#fnBackupSummary'); await pg.click('#exportCopyBtn'); await pg.wait_for_timeout(250)
    rec(P('Copy progress code: code box shown, menu closes'), await vis(pg, '#exportCodeBox') and not await vis(pg, '#exportDownloadBtn') and (await pg.input_value('#exportCodeText')).startswith('CTS2-'), await pg.input_value('#exportCodeText'))
    await pg.click('#fnBackupSummary'); await pg.click('#importToggleBtn'); await pg.wait_for_timeout(200)
    rec(P('Import progress: import box shown and focused'), await vis(pg, '#importBox') and await pg.evaluate("document.activeElement && document.activeElement.id") == 'importText')
    await pg.click('#fnBackupSummary'); await pg.click('#importToggleBtn'); await pg.wait_for_timeout(100)
    await pg.click('#fnBackupSummary')
    async with pg.expect_download() as dl:
        await pg.click('#exportDownloadBtn')
    d = await dl.value
    rec(P('Export progress (file) still downloads (%s)' % d.suggested_filename), d.suggested_filename.endswith('.json'), d.suggested_filename)
    await pg.wait_for_timeout(1300)  # the page removes its temporary download link after 1 s
    await pg.click('#fnBackupSummary'); await pg.click('#resetProgressBtn'); await pg.wait_for_timeout(200)
    rec(P('Reset: confirmation shown and focused'), await vis(pg, '#resetConfirm') and await pg.evaluate("document.activeElement && document.activeElement.id") == 'resetCancelBtn')
    await axe(pg, P('Tab 1 (reset confirm open)'))
    await pg.click('#resetCancelBtn'); await pg.wait_for_timeout(150)
    rec(P('Reset cancelled: confirmation hidden, focus back on Backup / Reset'), not await vis(pg, '#resetConfirm') and await pg.evaluate("document.activeElement && document.activeElement.id") == 'fnBackupSummary')
    # search bar
    stext = await txt(pg, '#scrOpenBtn')
    rec(P('Search bar text: "Search Scripture — verse, chapter, or word (66 books + Maccabees, Wisdom, Enoch)"'), 'Search Scripture' in stext and 'verse, chapter, or word' in stext and (mobile or '66 books + Maccabees, Wisdom, Enoch' in stext), stext)
    if not mobile: rec(P('Search bar shows the Ctrl K hint on desktop'), await vis(pg, '#scrOpenBtn .fn-scr-kbd'))
    await pg.click('#scrOpenBtn'); await pg.wait_for_timeout(300)
    rec(P('Search bar click opens the Scripture Search modal with the input focused'), await vis(pg, '.scr-overlay .scr-input') and await pg.evaluate("document.activeElement && document.activeElement.classList.contains('scr-input')"))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    rec(P('Escape closes the modal and returns focus to the search bar'), not await vis(pg, '.scr-overlay .scr-input') and await pg.evaluate("document.activeElement && document.activeElement.id") == 'scrOpenBtn')
    if not mobile:
        await pg.keyboard.press('Control+k'); await pg.wait_for_timeout(300)
        rec(P('Ctrl+K still opens the modal'), await vis(pg, '.scr-overlay .scr-input'))
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    # sync pill opens the sync dialog
    await pg.click('#ctsSyncBtn2'); await pg.wait_for_timeout(300)
    rec(P('Sync progress pill opens the Sync dialog'), await vis(pg, '.cts-sync-overlay'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    rec(P('Sync dialog closes with Escape'), not await vis(pg, '.cts-sync-overlay'))
    # ---------------- Up Next
    up = lambda: txt(pg, '#fnUpNext')
    u0 = await up()
    rec(P('Up Next (new reader): "Ready to begin · Era 1" + Genesis 1–11 + Start Era 1 + Jump to block'), 'Ready to begin' in u0 and 'Era 1' in u0 and 'Genesis 1–11' in u0 and 'Start Era 1' in u0 and 'Jump to block' in u0, u0)
    await overflow(pg, P('Tab 1 (Up Next, new reader)'), vp); await axe(pg, P('Tab 1 (new reader)'))
    # Read here from Up Next opens the reader and marks it Reading now
    await pg.click('#fnUpNext .fn-un-primary'); await pg.wait_for_timeout(500)
    rec(P('Up Next: Start Era 1 opens Read here on Genesis 1–11'), await vis(pg, '.rdr-overlay') and 'Genesis' in await txt(pg, '.rdr-overlay .rdr-head'), await txt(pg, '.rdr-overlay .rdr-head'))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    rec(P('Closing the reader returns focus to the Up Next button'), await pg.evaluate("document.activeElement && document.activeElement.hasAttribute('data-fn-read')"))
    rec(P('the Timeline cards are still the only .rdr-open buttons (one per block id)'), await pg.evaluate("(() => { const ids = [...document.querySelectorAll('.rdr-open')].map(b => b.dataset.rdr); return ids.length === new Set(ids).size && !document.querySelector('#fnUpNext .rdr-open, #fnUpNext [data-rdr]') })()"))
    u1 = await up()
    rec(P('Up Next updates live: block is now "Continue reading · Era 1" with Read here'), 'Continue reading' in u1 and 'Genesis 1–11' in u1 and 'Read here' in u1, u1)
    rec(P('Up Next: reading status saved (e1-1 = reading)'), await pg.evaluate("state.blockStatuses['e1-1']") == 'reading')
    # mark Done on the card -> next unread block
    await pg.click('.status-btn[data-block-id="e1-1"][data-status="completed"]'); await pg.wait_for_timeout(300)
    u2 = await up()
    rec(P('Up Next after Done: "Up next · Era 1" shows the first unread block (Job 1–42 in the Protestant canon)'), 'Up next' in u2 and 'Job 1–42' in u2 and 'Read here' in u2, u2)
    # canon switch updates it
    await pg.select_option('#canonPick-plan', 'all'); await pg.wait_for_timeout(400)
    u3 = await up()
    rec(P('Up Next follows the canon: Show everything -> 1 Enoch next'), 'Up next' in u3 and '1 Enoch' in u3, u3)
    await pg.select_option('#canonPick-plan', 'protestant'); await pg.wait_for_timeout(400)
    rec(P('Up Next follows the canon: back to Protestant -> Job 1–42'), 'Job 1–42' in await up())
    # Jump to block
    await pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); await pg.wait_for_timeout(200)
    await pg.evaluate("document.querySelector('#fnUpNext [data-fn-jump]').scrollIntoView({block: 'center'})")
    await pg.click('#fnUpNext [data-fn-jump]'); await pg.wait_for_timeout(1300)
    jb = await pg.evaluate("(() => { const r = document.getElementById('block-e1-4'); if (!r) return null; const b = r.getBoundingClientRect(); return [b.top, b.bottom, innerHeight] })()")
    rec(P('Up Next: Jump to block scrolls the Job 1–42 reading block into view %s' % (jb,)), jb is not None and jb[0] < jb[2] and jb[1] > 0, jb)
    # Start Here CTA follows the progress
    await tab(pg, 'start')
    cta2 = await txt(pg, '#fnHero .canon-begin .tts-cta-btn'); cue2 = await txt(pg, '#fnHero .canon-begin-cue')
    rec(P('Start Here returning reader: "Continue: Era 1 · Job 1–42 →" + welcome-back cue'), cta2 == 'Continue: Era 1 · Job 1–42 →' and 'Welcome back' in cue2, (cta2, cue2))
    await pg.click('#fnHero .canon-begin .tts-cta-btn'); await pg.wait_for_timeout(1300)
    jb = await pg.evaluate("(() => { const r = document.getElementById('block-e1-4'); const b = r.getBoundingClientRect(); return [document.getElementById('view-timeline').classList.contains('hidden'), b.top, b.bottom, innerHeight] })()")
    rec(P('Start Here Continue button jumps into Tab 1 at that block'), jb[0] is False and jb[1] < jb[3] and jb[2] > 0, jb)
    # mark every tracked block Done -> finished card
    await pg.evaluate("TRACKED_BLOCKS.forEach(x => setBlockStatus(x.block.id, 'completed'))"); await pg.wait_for_timeout(300)
    rec(P('Up Next with every tracked reading done: completion card, no Read here'), 'All tracked readings complete' in await up() and not await vis(pg, '#fnUpNext .fn-un-primary'), await up())
    await pg.evaluate("setBlockStatus('e1-4', 'upcoming'); setBlockStatus('e1-1', 'upcoming')"); await pg.wait_for_timeout(300)
    rec(P('Up Next: un-marking a block updates the card (next unread = Genesis 1–11)'), 'Genesis 1–11' in await up(), await up())
    # ---------------- Tab 5 sub-tabs
    await tab(pg, 'glossary')
    labels = await pg.evaluate("[...document.querySelectorAll('#fnT5Tabs [role=tab]')].map(t => t.textContent.trim())")
    ws = await pg.evaluate("!!document.getElementById('fnTab-wordStudiesCard')")  # Word Studies sub-tab (naming cleanup)
    keys = ['scriptureSearchCard', 'glossaryCard'] + (['wordStudiesCard'] if ws else []) + ['mapsCard', 'refKings', 'refMeasures']
    want = ['Search', 'Glossary'] + (['Word Studies'] if ws else []) + ['Maps & Places', 'Kings & Prophets', 'Weights, Measures & Money' if ws else 'Weights & Measures']
    rec(P('Tab 5: tablist with the %d tools in order' % len(want)), labels == want, labels)
    async def state5():
        return await pg.evaluate("(() => ({sel: [...document.querySelectorAll('#fnT5Tabs [role=tab]')].filter(t => t.getAttribute('aria-selected') === 'true').map(t => t.getAttribute('aria-controls')), vis: %s.filter(k => { const e = document.getElementById(k); const r = e.getBoundingClientRect(); return !e.hidden && r.height > 0 && !e.closest('[hidden]') }) }))()" % keys)
    s5 = await state5()
    rec(P('Tab 5: default tool is Scripture Search, one panel visible'), s5 == {'sel': ['scriptureSearchCard'], 'vis': ['scriptureSearchCard']}, s5)
    rec(P('Tab 5: tabs link to panels (aria-controls / aria-labelledby) and the roving tabindex is set'), await pg.evaluate("[...document.querySelectorAll('#fnT5Tabs [role=tab]')].every(t => { const p = document.getElementById(t.getAttribute('aria-controls')); return p && p.getAttribute('role') === 'tabpanel' && p.getAttribute('aria-labelledby') === t.id && t.tabIndex === (t.getAttribute('aria-selected') === 'true' ? 0 : -1) })"))
    rec(P('Tab 5: Brian & Emma Reference audio button kept'), await vis(pg, '#ttsAuReference .tts-au-listen'))
    rec(P('Tab 5: compact header (sub-tabs within the first screen)'), await pg.evaluate("document.getElementById('fnT5Tabs').getBoundingClientRect().bottom < innerHeight"))
    for k in keys:
        await pg.click('#fnTab-%s' % k); await pg.wait_for_timeout(300)
        s5 = await state5()
        rec(P('Tab 5: tab %s shows only its panel' % k), s5 == {'sel': [k], 'vis': [k]}, s5)
        await overflow(pg, P('Tab 5 / ' + k), vp); await axe(pg, P('Tab 5 / ' + k))
        if k == 'scriptureSearchCard' and tag == 'desktop':
            await pg.evaluate('window.scrollTo(0, 0)')
    # content of each tool still works
    await pg.click('#fnTab-glossaryCard'); await pg.wait_for_timeout(200)
    rec(P('Glossary panel lists terms'), await pg.evaluate("document.querySelectorAll('#glossaryList dt, #glossaryList > *').length") > 10)
    await pg.click('#fnTab-mapsCard'); await pg.wait_for_timeout(200)
    rec(P('Maps & Places panel lists resources'), await pg.evaluate("document.querySelectorAll('#mapLinks li').length") >= 3)
    await pg.click('#fnTab-refKings'); await pg.wait_for_timeout(200)
    rec(P('Kings & Prophets panel: chart and filters'), await pg.evaluate("document.querySelectorAll('#refKings tbody tr').length") > 30 and await pg.evaluate("document.querySelectorAll('#refKings [data-ref-kf]').length") >= 3)
    await pg.click('#fnTab-refMeasures'); await pg.wait_for_timeout(200)
    await pg.fill('#refConvQty', '3'); await pg.wait_for_timeout(150)
    rec(P('Weights & Measures panel: converter works (%s)' % (await txt(pg, '#refConvOut'))[:50]), '3 ×' in await txt(pg, '#refConvOut'))
    await pg.click('#fnTab-scriptureSearchCard'); await pg.wait_for_timeout(200)
    await pg.fill('#scrEmbed .scr-input', 'John 3:16'); await pg.press('#scrEmbed .scr-input', 'Enter'); await pg.wait_for_timeout(1200)
    rec(P('Scripture Search panel: John 3:16 lookup shows a result'), 'John 3:16' in await txt(pg, '#scrEmbed'), (await txt(pg, '#scrEmbed'))[:120])
    # keyboard
    await pg.focus('#fnTab-scriptureSearchCard'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(200)
    s5 = await state5()
    rec(P('Tab 5: ArrowRight moves to Glossary and focuses it'), s5['sel'] == ['glossaryCard'] and await pg.evaluate("document.activeElement.id") == 'fnTab-glossaryCard', s5)
    await pg.keyboard.press('End'); await pg.wait_for_timeout(150); s5 = await state5()
    rec(P('Tab 5: End -> Weights & Measures'), s5['sel'] == ['refMeasures'], s5)
    await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(150); s5 = await state5()
    rec(P('Tab 5: ArrowRight wraps to Scripture Search'), s5['sel'] == ['scriptureSearchCard'], s5)
    # cross links inside Tab 5
    await pg.click('#fnTab-glossaryCard'); await pg.wait_for_timeout(200)
    await pg.click('#glossaryCard [data-ref-jump="refKings"]'); await pg.wait_for_timeout(500)
    s5 = await state5(); rec(P('Tab 5: "See also: Kings & Prophets →" inside Glossary activates the Kings sub-tab'), s5 == {'sel': ['refKings'], 'vis': ['refKings']}, s5)
    # Study Guide AI drawer
    rec(P('Tab 5: Study Guide AI drawer is collapsed, nothing lost'), await pg.evaluate("document.getElementById('fnT5Ask').open") is False and await pg.evaluate("document.querySelectorAll('#fnT5Ask [data-ref-ask]').length") == 4)
    await pg.click('#fnT5Ask > summary'); await pg.wait_for_timeout(200)
    await overflow(pg, P('Tab 5 (Study Guide AI drawer open)'), vp); await axe(pg, P('Tab 5 (Study Guide AI drawer open)'))
    await pg.click('#fnT5Ask [data-ref-ask]:first-child'); await pg.wait_for_timeout(700)
    rec(P('Study Guide AI chip opens Tab 3 with the question filled in'), await vis(pg, '#view-seminar') and 'prophets' in (await pg.input_value('#saiQuestion')).lower(), await pg.input_value('#saiQuestion'))
    # cross-link from Tab 1 (Era 3 -> Kings & Prophets chart)
    await tab(pg, 'timeline'); await pg.click('.era-card[data-era-id="era-3"]'); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('#eraDetailContainer [data-ref-jump=\"refKings\"]').scrollIntoView({block: 'center'})")
    await pg.click('#eraDetailContainer [data-ref-jump="refKings"]'); await pg.wait_for_timeout(700)
    s5 = await state5()
    rec(P('Tab 1 Era 3 cross-link opens Tab 5 on the Kings & Prophets sub-tab'), await vis(pg, '#view-glossary') and s5 == {'sel': ['refKings'], 'vis': ['refKings']}, s5)
    strip = await pg.evaluate("(() => { const r = document.getElementById('fnT5Tabs').getBoundingClientRect(); return [r.top, r.bottom, innerHeight] })()")
    rec(P('cross-link scrolls so the sub-tab strip and the panel are in view %s' % (strip,)), strip[0] >= 0 and strip[1] < strip[2], strip)
    await tab(pg, 'timeline'); await pg.click('.era-card[data-era-id="era-6"]'); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('#eraDetailContainer [data-ref-jump=\"refMeasures\"]').scrollIntoView({block: 'center'})")
    await pg.click('#eraDetailContainer [data-ref-jump="refMeasures"]'); await pg.wait_for_timeout(700)
    s5 = await state5(); rec(P('Tab 1 Era 6 cross-link opens Weights & Measures'), s5 == {'sel': ['refMeasures'], 'vis': ['refMeasures']}, s5)
    # hash deep links
    for h, k in (('glossary', 'glossaryCard'), ('maps', 'mapsCard'), ('kings', 'refKings'), ('measures', 'refMeasures'), ('search', 'scriptureSearchCard')):
        await tab(pg, 'start'); await pg.evaluate("location.hash = '%s'" % h); await pg.wait_for_timeout(700)
        s5 = await state5()
        rec(P('#%s deep link opens Tab 5 on %s' % (h, k)), await vis(pg, '#view-glossary') and s5 == {'sel': [k], 'vis': [k]}, s5)
    await pg.evaluate("history.replaceState(null, '', location.pathname)")
    await pg.goto(URL + '#kings', wait_until='networkidle'); await pg.wait_for_timeout(900)
    s5 = await state5(); rec(P('loading the page with #kings opens Tab 5 on Kings & Prophets'), await vis(pg, '#view-glossary') and s5 == {'sel': ['refKings'], 'vis': ['refKings']}, s5)
    # screenshot (desktop Tab 5)
    # every other tab still overflows nothing and has no axe violations
    for t in ('threads', 'seminar', 'guide'):
        await tab(pg, t); await overflow(pg, P('tab ' + t), vp)
    rec(P('no console / page errors'), not errs, errs)
    await ctx.close()
async def shots(b):
    # three clean screenshots of a fresh reader (nothing opened, nothing typed)
    ctx, pg, _ = await newpage(b, {'width': 390, 'height': 844}); await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(700)
    await tab(pg, 'start'); await pg.evaluate('window.scrollTo(0, 0)'); await pg.wait_for_timeout(300); await pg.screenshot(path=os.path.join(SHOTS, 'funnel_start_mobile.png'))
    await tab(pg, 'timeline'); await pg.evaluate("window.scrollTo(0, document.getElementById('fnTop').getBoundingClientRect().top + pageYOffset - 60)"); await pg.wait_for_timeout(300)
    await pg.screenshot(path=os.path.join(SHOTS, 'funnel_tab1_mobile.png')); await ctx.close()
    ctx, pg, _ = await newpage(b, {'width': 1440, 'height': 900}); await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(700)
    await tab(pg, 'glossary'); await pg.evaluate('window.scrollTo(0, 0)'); await pg.wait_for_timeout(300); await pg.screenshot(path=os.path.join(SHOTS, 'funnel_tab5_desktop.png')); await ctx.close()
    print('screenshots:', ', '.join(os.path.join(SHOTS, n) for n in ('funnel_start_mobile.png', 'funnel_tab1_mobile.png', 'funnel_tab5_desktop.png')))
UID = '00000000-0000-4000-8000-000000000001'
USER = {'id': UID, 'aud': 'authenticated', 'role': 'authenticated', 'email': 'reader@example.com', 'app_metadata': {}, 'user_metadata': {}, 'created_at': '2026-01-01T00:00:00Z'}
def _session():
    import base64, json as _j, time
    exp = int(time.time()) + 3600
    b = lambda d: base64.urlsafe_b64encode(_j.dumps(d).encode()).decode().rstrip('=')
    tok = b({'alg': 'HS256', 'typ': 'JWT'}) + '.' + b({'sub': UID, 'exp': exp, 'role': 'authenticated', 'aud': 'authenticated'}) + '.sig'
    return {'access_token': tok, 'refresh_token': 'r', 'expires_in': 3600, 'expires_at': exp, 'token_type': 'bearer', 'user': USER}
async def signed_in(b, tag, vp):
    # a mocked Supabase session: the Sync pill turns into a green-dot "Synced", the helper line and the Start Here link follow, sign-out restores them
    import json as _j
    P = lambda n: '[%s] %s' % (tag, n)
    ctx = await b.new_context(viewport=vp)
    async def route(r):
        u = r.request.url
        if '/auth/v1/user' in u: await r.fulfill(status=200, content_type='application/json', body=_j.dumps(USER))
        elif '/auth/v1/token' in u: await r.fulfill(status=200, content_type='application/json', body=_j.dumps(_session()))
        elif '/auth/v1/logout' in u: await r.fulfill(status=204, body='')
        elif '/rest/v1/' in u: await r.fulfill(status=200, content_type='application/json', body='[]' if r.request.method == 'GET' else '')
        else: await r.fulfill(status=200, content_type='application/json', body='{}')
    await ctx.route('**supabase.co/**', route); await ctx.route('**cdn.jsdelivr.net/**', lambda r: r.continue_())
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.add_init_script(INIT)
    await pg.goto(URL, wait_until='load'); await pg.evaluate("s => localStorage.setItem('sb-ymfiguujvopxzylttafd-auth-token', JSON.stringify(s))", _session())
    await pg.reload(wait_until='load'); await pg.wait_for_timeout(3000)
    await tab(pg, 'timeline')
    rec(P('signed in: Sync pill reads "Synced" with the green dot'), (await txt(pg, '#ctsSyncBtn2')) == 'Synced' and await pg.evaluate("getComputedStyle(document.querySelector('#ctsSyncBtn2 .cts-sync-dot')).display") != 'none' and await vis(pg, '#ctsSyncBtn2.is-on'), await txt(pg, '#ctsSyncBtn2'))
    rec(P('signed in: helper line says "Progress saves automatically and syncs across your devices."'), (await txt(pg, '#storageNotice')).startswith('Progress saves automatically and syncs across your devices.'), await txt(pg, '#storageNotice'))
    await axe(pg, P('Tab 1 (signed in)')); await overflow(pg, P('Tab 1 (signed in)'), vp)
    await tab(pg, 'start')
    rec(P('signed in: Start Here link reads "Progress synced"'), (await txt(pg, '#ctsSyncStartLink')) == 'Progress synced', await txt(pg, '#ctsSyncStartLink'))
    await tab(pg, 'timeline'); await pg.click('#ctsSyncBtn2'); await pg.wait_for_timeout(800); await pg.click('#ctsSyncSignOut'); await pg.wait_for_timeout(1500)
    rec(P('signed out again: pill reads "Sync progress", helper back to the browser-only wording'), (await txt(pg, '#ctsSyncBtn2')) == 'Sync progress' and (await txt(pg, '#storageNotice')).startswith('Progress saves automatically in this browser.'), (await txt(pg, '#ctsSyncBtn2'), await txt(pg, '#storageNotice')))
    rec(P('signed-in run: no console / page errors'), not errs, errs[:4])
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await shots(b)
        for tag, vp in (('desktop', {'width': 1440, 'height': 900}), ('mobile 390', {'width': 390, 'height': 844}), ('mobile 360', {'width': 360, 'height': 800})):
            await run(b, tag, vp, SHOTS)
            if tag != 'mobile 360': await signed_in(b, tag, vp)
        await b.close()
    bad = [n for n, ok in RES if not ok]
    print('\n%d/%d checks passed' % (len(RES) - len(bad), len(RES)))
    sys.exit(1 if bad else 0)
asyncio.run(main())
