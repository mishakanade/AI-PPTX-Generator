"""Undo: earlier versions of the presentation, so that an unlucky change can be taken back.

Before every change to the content (an edit, an AI fix, a slide rewritten, a photo swapped)
remember() keeps the current text and photos. undo() brings the last kept version back.
Only the content is kept: the design can be changed back freely anyway.

A new presentation (generated, or a project opened) starts with an empty history: undoing
into a different presentation would be more confusing than helpful.
"""
import streamlit as st

MAX_VERSIONS = 10


def remember(label):
    """Keep the current version before it is changed. label says what the change is."""
    if "deck" not in st.session_state:
        return
    history = st.session_state.setdefault("history", [])
    # the photos dict is changed in place by photo actions, so it is copied; Photo objects are not changed
    history.append({"deck": st.session_state["deck"], "photos": dict(st.session_state.get("photos", {})),
                    "label": label})
    del history[:-MAX_VERSIONS]


def last_change():
    """What undo() would take back, or None when there is nothing to undo."""
    history = st.session_state.get("history") or []
    return history[-1]["label"] if history else None


def undo():
    """Bring back the version before the last change. Used as a button callback."""
    history = st.session_state.get("history") or []
    if not history:
        return
    version = history.pop()
    st.session_state["deck"] = version["deck"]
    st.session_state["photos"] = version["photos"]
    st.session_state.pop("rendered_design", None)      # the file is drawn again
    st.session_state["edit_version"] = st.session_state.get("edit_version", 0) + 1   # forms show it
