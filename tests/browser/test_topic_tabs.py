"""P05 tema-tabs in app.js (deferred from story 7): ← → Home End follow the neighbouring tab's link,
wrap at the ends, and the newly selected tab has focus on the new page."""

import pytest
from playwright.sync_api import expect

from courses import services
from tests.test_topic_page import ready_source, topic_url


@pytest.fixture
def topic_page(student, logged_in_page, url):
    ida = student("ida@example.no")
    topic = services.create_topic(services.create_course(ida, "Databaser"), "Normalisering")
    ready_source(topic)
    page = logged_in_page(ida)

    def go_by_key(key, to):
        page.keyboard.press(key)
        page.wait_for_url(url(topic_url(topic, to)))
        expect(page.locator(f"#tab-{to}")).to_have_attribute("aria-selected", "true")
        expect(page.locator(f"#tab-{to}")).to_be_focused()

    page.goto(url(topic_url(topic, "summary")))
    page.locator("#tab-summary").focus()
    return go_by_key


def test_p05_arrow_home_end_follow_the_neighbouring_tab_and_focus_it(topic_page):
    topic_page("ArrowRight", "quiz")
    topic_page("ArrowLeft", "summary")
    topic_page("End", "sources")
    topic_page("Home", "summary")


def test_p05_arrows_wrap_at_the_ends(topic_page):
    topic_page("ArrowLeft", "sources")
    topic_page("ArrowRight", "summary")


def test_p05_tab_counts_update_when_a_pending_source_turns_ready(student, logged_in_page, url):
    """The pending row's load-POST swaps the tema-tabs out of band, so the counts are right without a reload."""
    from django.core.files import File

    from ai import mock
    from ingestion.services import ingest

    ida = student("ida@example.no")
    topic = services.create_topic(services.create_course(ida, "Databaser"), "Normalisering")
    with open(mock.SAMPLE_PATH, "rb") as handle:
        ingest(topic, upload=File(handle, name=mock.SAMPLE_NAME), detail_level="medium")
    page = logged_in_page(ida)
    page.goto(url(topic_url(topic, "sources")))
    expect(page.locator(".status-label--ready")).to_have_text("Klar · 1 element fjernet")
    expect(page.locator("#tab-quiz")).not_to_have_text("Quiz · 0")
    expect(page.locator("#tab-selftest")).not_to_have_text("Test deg selv · 0 kort")
    expect(page.locator("#tab-sources")).to_have_attribute("aria-selected", "true")
