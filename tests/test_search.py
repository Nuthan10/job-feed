from jobfeed.feed import load, search

JOBS = load("data/jobs.json")


def test_default_is_fresher_only_and_newest_first():
    out = search(JOBS)
    dates = [j["posted_on"] for j in out]
    assert dates == sorted(dates, reverse=True)
    assert len(out) == 206


def test_city_filter_is_case_and_alias_insensitive():
    a = search(JOBS, city="bangalore")
    b = search(JOBS, city="BENGALURU")
    assert a and a == b
    assert all(j["city"] == "Bengaluru" for j in a)
    assert search(JOBS, city="gurgaon") == search(JOBS, city="Gurugram")


def test_role_contains_is_case_insensitive_on_title():
    out = search(JOBS, city="Pune", role_contains="ANALYST")
    assert out and all("analyst" in j["title"].lower() and j["city"] == "Pune" for j in out)


def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))


def test_blank_filters_are_ignored_and_input_not_mutated():
    snapshot = [dict(j) for j in JOBS]
    assert search(JOBS, city="  ", role_contains="") == search(JOBS)
    assert JOBS == snapshot


def test_unknown_city_returns_empty_list():
    assert search(JOBS, city="Atlantis") == []
