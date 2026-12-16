from io import StringIO

import pytest
from django.core.management import call_command


@pytest.mark.django_db
def test_models_have_no_missing_migrations():
    """A model change without its migration fails here, not in production.

    New or removed fields already break other tests, but options such as `max_length`, `choices`,
    `default`, indexes or `ordering` do not: the test database is built from the migrations, so
    the real schema would silently diverge from the models.
    """
    out = StringIO()
    try:
        call_command("makemigrations", check=True, dry_run=True, stdout=out)
    except SystemExit:
        pytest.fail(f"Missing migrations; run `manage.py makemigrations`:\n{out.getvalue()}")
