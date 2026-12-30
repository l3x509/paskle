# Paskle usage counts (anonymous, private)

Paskle counts how it's used as **daily totals in your own Supabase**, like
"2026-12-30 · finished · exam:permit · 37". Nothing identifies anyone: no cookies, IP addresses,
device IDs or account IDs are sent or stored, and browsers that send Do Not Track or Global Privacy
Control are skipped. The website and the app (web and Android) use the same counter.

## Turn it on

1. Create the Supabase project and run `supabase/schema.sql` (steps 1 in `ACCOUNTS.md`). The counts
   table, the `count_event` function and two views are at the end of that file.
2. Put the project URL and publishable key in `config.js`. Accounts can stay off: counting works without them.
3. Bump `VERSION` in `sw.js`, run `python3 tools/make_pages.py`, commit and push. Android counts from its next build.

## Read the numbers

In Supabase, **SQL Editor**:

```sql
select * from counts_summary;   -- each event and key: last 7 days, last 30 days, all time
select * from counts_by_day;    -- day by day, last 30 days
```

Only you can read them (the app and website can add to the totals but not see them).

## What is counted

| event | key | when |
|---|---|---|
| `visit` | home, permit, cna, hha | a website page is opened (once per visit) |
| `source` | google, facebook, whatsapp, direct, shared_link, ref:… | where the visit came from (once per visit) |
| `start` | permit, cna, hha, home | "Practice" / "Start" button on the website |
| `play_click` | page | "Get the Android app" tapped |
| `share` | permit, cna, hha, site, app | a Share button (website or app) |
| `app_open` | web, android | the app is opened (once per visit) |
| `lang` | both, fr, es, en | language in use (once per visit) |
| `exam` | permit, cna, hha | exam being studied (once per visit) |
| `version` | 1.1.0 … | Android app version (once per visit) |
| `link_open` | permit, cna, hha | the app opened from a shared or website link |
| `onboarded` | permit, cna, hha | a new person finished setup |
| `started` / `finished` | practice:permit, exam:cna, … | practice sessions and practice exams |
| `guide` | permit, cna, hha | a study guide chapter opened |
| `word_quiz` | permit, cna, hha | the key-terms quiz started |
| `signin` | email, google | someone signed in (when accounts are on) |

`finished ÷ started` per exam is your completion rate; `onboarded` per day is new learners.

**Tip:** add `?ref=` to links you post, like `paskleapp.com/?ref=facebook` or `paskleapp.com/cna?ref=flyer`.
Each tag shows up as its own `source`, so you can see which posts bring people in.

To add an event: add its name to the list in `count_event` (re-run that part of `schema.sql`), then
call `countEvent("name", "key")` in `app.html` or `count(...)` in `tools/site.template.js`.
