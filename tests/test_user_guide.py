"""In-app how-to drawer reads the shared docs/USER_GUIDE.md."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

from portfolio_analytics.ui.guide import GUIDE_PATH, load_guide

APP = Path(__file__).resolve().parents[1] / 'app.py'


def test_guide_file_splits_into_drawer_tabs():
    assert GUIDE_PATH.name == 'USER_GUIDE.md' and GUIDE_PATH.exists()
    intro, sections = load_guide()
    assert intro.startswith('Portfolio Analytics turns a portfolio file')
    assert 'Open it at' not in intro and not intro.startswith('#')
    names = [name for name, _ in sections]
    assert names == ['Getting started', 'Dashboard', 'Metrics', 'Deep Analytics', 'AI Copilot', 'Good to know']
    assert all(body and not body.startswith('## ') for _, body in sections)
    assert '| 1-Day VaR (95%) |' in dict(sections)['Metrics']


def test_launcher_opens_guide_drawer():
    app = AppTest.from_file(APP).run(timeout=60)
    button = next(b for b in app.button if b.key == 'open_guide')
    assert button.label == 'Click to learn how to use'
    app = button.click().run(timeout=60)
    assert not app.exception
    assert [t.label for t in app.tabs][:6] == ['Getting started', 'Dashboard', 'Metrics', 'Deep Analytics', 'AI Copilot', 'Good to know']
