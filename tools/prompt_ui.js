    // =========================================================================
    // LIVE SEMINAR PROMPT (TAKE-IT-WITH-YOU) — STARTS AT ERA 1
    // =========================================================================
    function buildSeminarPrompt(era, block, mode) {
      const ref = block.ref;
      const focus = {
        full: 'Lead a full seminar in four parts: (1) what the passage says, (2) its historical and literary context, (3) how it connects to earlier and later Scripture, and (4) how major traditions interpret its central theological questions.',
        socratic: 'Run a Socratic discussion: ask me probing questions about what the text says and means, one at a time, and push my thinking deeper based on my answers.',
        traditions: 'Compare how Catholic, Orthodox, and the major Protestant traditions (and Jewish readings, where the passage is in the Hebrew Bible) interpret the central themes and debated verses of this reading.',
        wordstudy: 'Point out a few key words where the original Hebrew, Aramaic, or Greek carries nuance a translation may not show. Use only well-established meanings, and say plainly when scholars are unsure.'
      }[mode] || '';
      const canonNote = block.canon === 'extra-canonical'
        ? `\nNote: ${ref} is extra-canonical. It is not in the Protestant or Catholic Bible. Treat it as a historical document, keep it clearly separate from Scripture, and never use it as proof for a doctrine.\n`
        : block.canon === 'deuterocanonical'
          ? `\nNote: ${ref} is deuterocanonical. It is Scripture in Catholic and Orthodox Bibles but not in Protestant Bibles. Say so whenever you draw on it.\n`
          : block.canon === 'historical-context'
            ? `\nNote: this block is historical background, not a biblical book. Keep historical claims separate from what Scripture says.\n`
            : '';
      return [
        `Please lead a seminar-style Bible study with me on ${ref} (${era.title.replace(/^\d+\.\s*/, '')}).`,
        canonNote,
        `Focus: ${focus}`,
        '',
        'Ground rules for you:',
        '1. Treat the biblical text as the primary source. Everything else is secondary.',
        '2. Cite chapter and verse for every claim you make, and quote the verse when exact wording matters.',
        '3. Label each statement clearly as one of: "The text says", "The text implies", "Interpretation (name the tradition)", "Historical background", or "The text doesn\'t say".',
        '4. Present the major Christian traditions fairly (Catholic, Orthodox, and the main Protestant families), plus Jewish readings where the passage is in the Hebrew Bible. Describe each at its best and do not advocate for or rank any of them.',
        '5. Whenever you mention a deuterocanonical or extra-canonical source, label it as such.',
        '6. If the text is silent or the answer is uncertain, say "the text doesn\'t say" rather than speculate. Never invent quotations, and never attribute views to unnamed "scholars".',
        '7. Lead the discussion: ask me one question at a time and wait for my answer before going on.',
        '8. Stay on this passage and its theology. If I ask about anything outside that, reply only: "That\'s outside this study. You may want to look it up with a general search engine." Do not name or recommend any website or service.',
        '',
        `Start by asking me what stood out to me in ${ref}.`
      ].join('\n');
    }

    function initPromptBuilder() {
      const eraSel = document.getElementById('promptEraSelect');
      const blockSel = document.getElementById('promptBlockSelect');
      const modeSel = document.getElementById('promptModeSelect');
      const preview = document.getElementById('generatedPromptPreview');
      const copyBtn = document.getElementById('copyPromptBtn');
      const copyLabel = document.getElementById('copyPromptLabel');
      const status = document.getElementById('copyPromptStatus');

      eraSel.innerHTML = ERAS.map((e) => `<option value="${e.id}">${e.badge}: ${e.shortTitle}</option>`).join('');
      eraSel.value = 'era-1';

      function populateBlocks() {
        const era = ERAS.find((e) => e.id === eraSel.value) || ERAS[0];
        blockSel.innerHTML = era.blocks.map((b) => {
          const tag = b.canon === 'extra-canonical' ? ' [Extra-Canonical · Not in Protestant Canon]'
            : b.canon === 'historical-context' ? ' [400-Yr Historical Context]'
            : b.canon === 'deuterocanonical' ? ' [Deuterocanonical · Not in Protestant Canon]'
            : ' [Protestant Canon]';
          return `<option value="${b.id}">${b.ref}${tag}</option>`;
        }).join('');
        updatePreview();
      }
      function updatePreview() {
        const era = ERAS.find((e) => e.id === eraSel.value) || ERAS[0];
        const block = era.blocks.find((b) => b.id === blockSel.value) || era.blocks[0];
        preview.value = buildSeminarPrompt(era, block, modeSel.value);
        status.textContent = '';
      }
      function copied(ok) {
        if (ok) {
          copyLabel.textContent = 'Copied ✓';
          status.textContent = 'Prompt copied. Paste it into your AI chat assistant.';
          showToast('Seminar prompt copied');
          setTimeout(() => { copyLabel.textContent = 'Copy prompt'; }, 2200);
        } else {
          preview.focus();
          preview.select();
          try { preview.setSelectionRange(0, preview.value.length); } catch (e) { /* ignore */ }
          status.textContent = 'Copying is blocked here. The prompt is selected: press Ctrl+C (Cmd+C on Mac), or long-press and choose Copy.';
        }
      }
      function legacyCopy() {
        preview.focus();
        preview.select();
        try { preview.setSelectionRange(0, preview.value.length); } catch (e) { /* ignore */ }
        let ok = false;
        try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
        return ok;
      }

      eraSel.addEventListener('change', populateBlocks);
      blockSel.addEventListener('change', updatePreview);
      modeSel.addEventListener('change', updatePreview);
      copyBtn.addEventListener('click', () => {
        const text = preview.value;
        const policy = document.permissionsPolicy || document.featurePolicy;
        const clipAllowed = !policy || !policy.allowsFeature || policy.allowsFeature('clipboard-write');
        if (clipAllowed && navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(() => copied(true)).catch(() => copied(legacyCopy()));
        } else {
          copied(legacyCopy());
        }
      });
      populateBlocks();
    }
