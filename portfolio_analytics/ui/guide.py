"""In-app "How to use" guide: a slim launcher card that opens a right-hand drawer.

The guide text lives in docs/USER_GUIDE.md, so the copy people read on GitHub
and the copy in the app are the same file. Each "## " heading becomes a tab.
"""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

import streamlit as st

GUIDE_PATH = Path(__file__).resolve().parents[2] / "docs" / "USER_GUIDE.md"
GUIDE_TITLE = "How to use Portfolio Analytics"


@lru_cache(maxsize=1)
def load_guide(path: Path = GUIDE_PATH) -> tuple[str, tuple[tuple[str, str], ...]]:
    """Split docs/USER_GUIDE.md into (intro, ((tab name, markdown), ...)).

    The intro is the text between the "# " title and the first "## " heading,
    without the sentence that links to the live app (visitors are already there).
    Each "## " heading becomes one tab in the drawer.
    """
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.MULTILINE)
    head, rest = parts[0], parts[1:]
    intro = re.sub(r"^# .*$", "", head, flags=re.MULTILINE).strip()
    intro = re.sub(r"\s*Open it at \[.*?\]\(.*?\)\.?", "", intro).strip()
    sections = tuple((rest[i].strip(), rest[i + 1].strip()) for i in range(0, len(rest), 2))
    return intro, sections


LAUNCHER_HTML = """
<div class="pa-guide-launcher">
  <span class="pa-guide-icon">?</span>
  <div>
    <div class="pa-guide-title">New here? Learn how to use this dashboard</div>
    <div class="pa-guide-sub">A two-minute tour: load a demo, read the risk numbers, ask the AI Copilot.</div>
  </div>
</div>
"""


@st.dialog(GUIDE_TITLE, width="large")
def show_guide() -> None:
    """Render the guide inside the drawer (a dialog restyled by APP_CSS)."""
    intro, sections = load_guide()
    with st.container(key="pa_guide_intro"):
        st.markdown(intro)
    tabs = st.tabs([name for name, _ in sections])
    for tab, (_, body) in zip(tabs, sections):
        with tab:
            st.markdown(body)


def render_guide_launcher() -> None:
    """Slim card with a button that opens the how-to drawer."""
    with st.container(key="pa_guide_launcher"):
        text_col, button_col = st.columns([5, 1.25], vertical_alignment="center")
        with text_col:
            st.markdown(LAUNCHER_HTML, unsafe_allow_html=True)
        with button_col:
            if st.button("Click to learn how to use", key="open_guide", type="primary", use_container_width=True):
                show_guide()
