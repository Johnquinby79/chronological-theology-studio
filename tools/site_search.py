# Site-wide search (tools/site_search.js + tools/site_search.css). Staging only until SITE_SEARCH_LIVE = True in tools/build_preview.py.
# Adds the script after the Scripture Search script (same main <script>, so it can extend scrSubmit / scrRenderKw / scrRenderRef) and the styles before the closing </style>.
import os
TOOLS = os.path.dirname(os.path.abspath(__file__))
def apply(s):
    css = open(os.path.join(TOOLS, 'site_search.css'), encoding='utf-8').read()
    js = open(os.path.join(TOOLS, 'site_search.js'), encoding='utf-8').read()
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('site search css anchor', s.count(anchor))
    s = s.replace(anchor, css + anchor)
    end = '  </' + 'script>\n</body>'
    assert s.count(end) == 1, ('site search js anchor', s.count(end))
    assert 'SITE-WIDE SEARCH' not in s, 'site search already present'
    return s.replace(end, js + end)
