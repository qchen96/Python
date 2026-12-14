"""Lab 3.5: test a Flask site without a browser, using Flask's built-in test client.

Run (from the campus_site folder):  python -m pytest -v
"""
import pytest

import app as site


@pytest.fixture
def client():
    site.app.config["TESTING"] = True
    site.MESSAGES.clear()
    with site.app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome!" in response.data


def test_course_list_shows_every_course(client):
    page = client.get("/courses").get_data(as_text=True)
    for course in site.COURSES:
        assert course["code"] in page


def test_topic_filter(client):
    page = client.get("/courses?topic=cloud").get_data(as_text=True)
    assert "CS612" in page and "CS627" not in page


def test_course_detail_and_case_insensitive_code(client):
    assert b"Python Programming" in client.get("/courses/cs661").data


def test_unknown_course_is_a_friendly_404(client):
    response = client.get("/courses/XX999")
    assert response.status_code == 404
    assert b"Page not found" in response.data


def test_contact_form_rejects_bad_input(client):
    response = client.post("/contact", data={"name": "", "email": "nope", "message": "hi"})
    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Please tell us your name." in page
    assert "valid email" in page
    assert "at least 10 characters" in page
    assert site.MESSAGES == []


def test_contact_form_accepts_good_input_and_redirects(client):
    response = client.post("/contact", data={"name": "Ada", "email": "ada@pace.edu",
                                             "message": "Hello from the test client!"})
    assert response.status_code == 302                        # Post/Redirect/Get
    page = client.get(response.headers["Location"]).get_data(as_text=True)
    assert "Thank you, Ada!" in page
    assert len(site.MESSAGES) == 1
