"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split()).lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _norm(text):
    return " ".join(text.split()).lower()

def _post_url(url):
    """URL without tracking params or fragment: 'https://x/1?utm_source=feed' -> 'x/1'."""
    u = urlsplit((url or "").strip().lower())
    return u.netloc + u.path.rstrip("/")

def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city + URL, ignoring
    case, city aliases and tracking params (the ?utm_... part of the URL)."""
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]).lower(),
             _post_url(j.get("url")))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs. Newest first.

    city: matched after normalizing, so 'bangalore', 'Bengaluru' and 'BENGALURU' all work.
    role_contains: case-insensitive substring of the job title.
    fresher_only: True keeps only posts that accept 0-1 years.
    """
    if fresher_only:
        pool = fresher_feed(jobs)
    else:
        pool = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        wanted = normalize_city(city)
        pool = [j for j in pool if j["city"] == wanted]
    if role_contains and role_contains.strip():
        needle = " ".join(role_contains.split()).lower()
        pool = [j for j in pool if needle in " ".join(j["title"].split()).lower()]
    return sorted(pool, key=lambda j: j["posted_on"], reverse=True)
