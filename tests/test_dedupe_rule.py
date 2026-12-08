from jobfeed.feed import dedupe, fresher_feed, load


def _job(**kw):
    base = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune",
            "experience": "Fresher", "posted_on": "2026-11-01", "url": "https://x/1"}
    return {**base, **kw}


def test_same_post_with_tracking_params_is_one_post():
    assert len(dedupe([_job(), _job(url="https://x/1?utm_source=feed")])) == 1


def test_same_title_company_city_but_different_url_is_a_different_post():
    assert len(dedupe([_job(url="https://x/1"), _job(url="https://x/2")])) == 2


def test_senior_twin_cannot_hide_a_fresher_post():
    senior = _job(experience="5+ years", url="https://x/1")
    fresher = _job(experience="Fresher", url="https://x/2")
    urls = [j["url"] for j in fresher_feed([senior, fresher])]
    assert urls == ["https://x/2"]


def test_real_data_keeps_the_300_originals_and_drops_the_25_copies():
    jobs = load("data/jobs.json")
    kept = {j["id"] for j in dedupe(jobs)}
    assert len(kept) == 300
    assert all(f"J{n:03d}" in kept for n in range(1, 301))


def test_missing_url_does_not_crash():
    a = _job(); a.pop("url")
    assert len(dedupe([a, dict(a)])) == 1
