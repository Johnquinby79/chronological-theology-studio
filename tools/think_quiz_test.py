import asyncio, sys, json
from playwright.async_api import async_playwright
URL = sys.argv[1]
N = 20
R = []
def rec(name, ok, info=''):
    R.append((name, bool(ok), info))

VIS = """e=>{const s=getComputedStyle(e);return !!(e.getClientRects().length && s.display!=='none' && s.visibility!=='hidden')}"""

async def tstate(pg, btn):
    return await btn.evaluate("""b=>{const p=document.getElementById(b.getAttribute('aria-controls'));
      return {aria:b.getAttribute('aria-expanded'), sign:b.querySelector('.ti-sign').textContent.trim(),
              vis: !!(p.getClientRects().length && getComputedStyle(p).display!=='none')};}""")

async def visible_qs(pg):
    return await pg.eval_on_selector_all('.qp-q', 'els=>els.map(e=>e.querySelector(".qp-legend").textContent.trim().slice(0,40))')

async def run(b, vp, name):
    ctx = await b.new_context(viewport=vp)
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    await pg.goto(URL); await pg.evaluate('localStorage.clear()'); await pg.reload()
    await pg.click('#tab-seminar')
    p = lambda s: f'[{name}] {s}'
    # framing line
    fr = await pg.inner_text('.ti-framing')
    rec(p('framing line exact'), fr.strip() == "These questions are for reflection. Many have no single agreed answer; the guides show what Scripture says, where it’s silent, and how traditions have read it, so you can think it through yourself.", fr[:60])
    # --- toggles ---
    btns = pg.locator('.ti-btn')
    rec(p('2 Think-it-through toggles in Era 1'), await btns.count() == 2)
    for i in range(2):
        btn = btns.nth(i)
        st = await tstate(pg, btn)
        rec(p(f'guide {i+1} starts collapsed'), st == {'aria': 'false', 'sign': '+', 'vis': False}, st)
        for action in ('click', 'click', 'Enter', 'Enter', 'Space', 'Space'):
            prev = await tstate(pg, btn)
            if action == 'click': await btn.click()
            else:
                await btn.focus(); await pg.keyboard.press(action)
            a = await tstate(pg, btn)
            want = prev['aria'] != 'true'
            rec(p(f'guide {i+1} {action} -> {"open" if want else "closed"}'), a['aria'] == str(want).lower() and a['sign'] == ('−' if want else '+') and a['vis'] == want, a)
    # open guide 1, check contents then verify survives a quiz re-render
    await btns.nth(0).click()
    txt = await pg.inner_text('#ti-panel-0')
    for h in ['What the text says', 'The tension', 'How traditions have approached it', 'What the text leaves open', 'A next step']:
        rec(p(f'guide 1 has part "{h}"'), h in txt)
    links = await pg.eval_on_selector_all('#ti-panel-0 a.gd-ref', 'els=>els.map(a=>a.href)')
    rec(p('guide 1 scripture links are NLT Bible Gateway'), links and all('biblegateway.com' in l and 'version=NLT' in l for l in links), len(links))
    # --- quiz ---
    rec(p('quiz shows exactly 2 questions at start'), len(await visible_qs(pg)) == 2)
    rec(p('no "Want two more?" before answering'), await pg.locator('.qp-more').count() == 0)
    prog = await pg.inner_text('#qpProgress')
    rec(p('progress 0 of 20'), prog.startswith('0 of 20'), prog)
    answered = 0; correct = 0
    seen = []
    data = await pg.evaluate('QUIZ_ERA1.map(q=>({id:q.id,ok:q.ok}))')
    batch = 0
    while True:
        qs = await visible_qs(pg); seen += qs
        # answer first question wrong (if possible) with click, second correctly via keyboard
        ids = await pg.eval_on_selector_all('.qp-q .qp-opt', 'els=>[...new Set(els.map(e=>e.dataset.qi))]')
        i0 = int(ids[0]); ok0 = data[i0]['ok']
        wrong0 = (ok0 + 1) % 3
        if batch % 2 == 0:
            await pg.click(f'.qp-opt[data-qi="{i0}"][data-oidx="{wrong0}"]')
        else:
            await pg.click(f'.qp-opt[data-qi="{i0}"][data-oidx="{ok0}"]'); correct += 1
        answered += 1
        # no 'more' after only one answered
        rec(p(f'batch {batch+1}: no "more" after only 1 of 2'), await pg.locator('.qp-more').count() == 0 and await pg.locator('.qp-wrap').count() == 0)
        # focus stays on clicked option
        foc = await pg.evaluate('document.activeElement && document.activeElement.className')
        rec(p(f'batch {batch+1}: focus preserved after answer'), 'qp-opt' in (foc or ''), foc)
        # locked: clicking another option on answered q changes nothing
        before = await pg.evaluate('JSON.stringify(state.quizAnswers)')
        await pg.click(f'.qp-opt[data-qi="{i0}"][data-oidx="{ok0}"]', force=True)
        rec(p(f'batch {batch+1}: answered question locks'), before == await pg.evaluate('JSON.stringify(state.quizAnswers)'))
        if len(ids) > 1:
            i1 = int(ids[1]); ok1 = data[i1]['ok']
            await pg.focus(f'.qp-opt[data-qi="{i1}"][data-oidx="0"]')
            tabs = 0
            while tabs < 4 and await pg.evaluate("document.activeElement.dataset.oidx") != str(ok1):
                await pg.keyboard.press('Tab'); tabs += 1
            await pg.keyboard.press('Enter' if batch % 2 == 0 else 'Space'); correct += 1; answered += 1
        fb = await pg.locator('.qp-feedback').count()
        rec(p(f'batch {batch+1}: explanation shown for each answered'), fb == len(ids), fb)
        prog = await pg.inner_text('#qpProgress')
        rec(p(f'batch {batch+1}: progress note'), prog.startswith(f'{answered} of {N} answered') and f'{correct} correct' in prog, prog)
        elinks = await pg.eval_on_selector_all('.qp-feedback a', 'els=>els.map(a=>a.href)')
        rec(p(f'batch {batch+1}: explanation links to NLT/source'), elinks and all(('version=NLT' in l) or l.startswith('https://sacred-texts.com') for l in elinks), len(elinks))
        live = await pg.inner_text('#qpLive')
        rec(p(f'batch {batch+1}: live region announces'), len(live) > 5)
        if batch == 1:
            # persistence: reload mid-way
            await pg.reload(); await pg.click('#tab-seminar')
            prog2 = await pg.inner_text('#qpProgress')
            rec(p('progress survives reload'), prog2.startswith(f'{answered} of {N}'), prog2)
            rec(p('guides collapsed again after reload'), (await tstate(pg, pg.locator('.ti-btn').nth(0)))['aria']=='false')
            await pg.locator('.ti-btn').nth(0).click()
            # open guide state is not persisted (ok). Check "more" still offered
            rec(p('"more" still offered after reload'), await pg.locator('.qp-more').count() == 1)
            # export/import roundtrip
            exp = await pg.evaluate('JSON.stringify(buildExportObject())')
            obj = json.loads(exp)
            rec(p('export contains quizBatch + answers'), 'quizBatch' in obj and sum(1 for k in obj['quizAnswers'] if k.startswith('era-1-q1')) == answered, str(obj['quizBatch']))
            await pg.evaluate('state.quizAnswers={};state.quizBatch={};saveState();renderSeminarView()')
            rec(p('cleared'), (await pg.inner_text('#qpProgress')).startswith('0 of'))
            await pg.evaluate("(t)=>{state=sanitizeState({...state,...JSON.parse(t)},{...state,quizAnswers:{},quizBatch:{}});saveState();renderSeminarView()}", exp)
            prog3 = await pg.inner_text('#qpProgress')
            rec(p('import restores progress'), prog3.startswith(f'{answered} of {N}'), prog3)
            rec(p('import restores batch (4 shown questions answered, more offered)'), await pg.locator('.qp-more').count() == 1)
        more = pg.locator('.qp-more')
        if await more.count():
            rec(p(f'batch {batch+1}: "Want two more?" appears'), (await more.inner_text()).strip() == 'Want two more?')
            await more.focus(); await pg.keyboard.press('Enter' if batch % 2 == 0 else 'Space')
            batch += 1
            nq = await visible_qs(pg)
            rec(p(f'batch {batch+1}: shows 2 new questions only'), len(nq) == 2 and not set(nq) & set(seen), nq)
            rec(p(f'batch {batch+1}: new questions unanswered'), await pg.locator('.qp-feedback').count() == 0)
            # guide 1 still open after re-render
            if batch == 1:
                st = await tstate(pg, btns.nth(0)) if await btns.count() else None
        else:
            break
    rec(p('all 10 batches reached'), batch == 9, batch)
    rec(p('no question repeated; 20 seen'), len(seen) == N and len(set(seen)) == N, len(seen))
    wrap = await pg.inner_text('.qp-wrap')
    rec(p('wrap-up shown with totals'), f'{answered} of {N}' in wrap and f'{correct} right' in wrap, wrap[:120])
    rec(p('no "more" button at end'), await pg.locator('.qp-more').count() == 0)
    # guide toggle survives re-renders
    st = await tstate(pg, pg.locator('.ti-btn').nth(0))
    rec(p('open guide stays open across quiz re-renders'), st['aria'] == 'true' and st['vis'], st)
    # restart
    await pg.click('.qp-restart')
    rec(p('restart resets to 0 of 20 and 2 questions'), (await pg.inner_text('#qpProgress')).startswith('0 of 20') and len(await visible_qs(pg)) == 2)
    # reset-all handler
    # other eras unchanged
    await pg.click('[data-sem-id="era-2"]')
    rec(p('Era 2: old quiz buttons present, no pool'), await pg.locator('.quiz-opt').count() > 0 and await pg.locator('.qp-q').count() == 0)
    rec(p('Era 2: has its own 2 guide toggles, no pool, no coming-later note'), await pg.locator('.ti-later').count() == 0 and await pg.locator('.ti-btn').count() == 2 and await pg.locator('.qp-q').count() == 0)
    await pg.locator('.quiz-opt').first.click()
    rec(p('Era 2: old quiz still answers'), await pg.locator('.quiz-opt').count() > 0 and 'Exactly right' in (await pg.inner_text('#seminarContentContainer')) or 'Takeaway' in (await pg.inner_text('#seminarContentContainer')))
    # mobile: no horizontal overflow
    ov = await pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
    rec(p('no horizontal overflow'), ov <= 1, ov)
    rec(p('no page errors'), not errs, errs[:3])
    await ctx.close()

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await run(b, {'width': 1440, 'height': 900}, 'desktop')
        await run(b, {'width': 390, 'height': 844}, 'mobile')
        await b.close()
    bad = [r for r in R if not r[1]]
    for n, ok, info in R:
        if not ok: print('FAIL', n, info)
    print(f'{len(R)-len(bad)}/{len(R)} checks passed')
    sys.exit(1 if bad else 0)
asyncio.run(main())
