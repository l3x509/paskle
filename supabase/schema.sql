-- Paskle accounts: run this once in the Supabase SQL editor (Project > SQL Editor > New query > paste > Run).
-- One row per account holds that person's progress. Row-level security means each signed-in
-- person can read and write only their own row; nobody else, and nothing signed out, can.

create table if not exists public.progress (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  data       jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  -- answers and word practice are small; this stops anyone from filling the database
  constraint progress_size check (pg_column_size(data) < 1000000)
);

alter table public.progress enable row level security;

drop policy if exists "read own progress"   on public.progress;
drop policy if exists "add own progress"    on public.progress;
drop policy if exists "change own progress" on public.progress;
drop policy if exists "delete own progress" on public.progress;

create policy "read own progress"   on public.progress for select to authenticated using ((select auth.uid()) = user_id);
create policy "add own progress"    on public.progress for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "change own progress" on public.progress for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "delete own progress" on public.progress for delete to authenticated using ((select auth.uid()) = user_id);

-- "Delete my account" in the app calls this. It removes the person's sign-in record;
-- their progress row goes with it (on delete cascade).
create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
begin
  if auth.uid() is null then
    raise exception 'not signed in';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;

revoke execute on function public.delete_my_account() from public, anon;
grant  execute on function public.delete_my_account() to authenticated;

-- ---------------------------------------------------------------------------------------------
-- Anonymous daily counts (content/COUNTS.md). Each row is a total for one day, one event and one
-- optional key, like "2026-12-30 · finished · exam:permit · 37". No cookies, IP addresses, device or
-- account IDs are sent or stored. The app and website add to the totals through count_event();
-- only you (the database owner, in the SQL Editor) can read them. Safe to run more than once.

create table if not exists public.daily_counts (
  day   date   not null default (now() at time zone 'utc')::date,
  event text   not null,
  key   text   not null default '',
  n     bigint not null default 0,
  primary key (day, event, key)
);
alter table public.daily_counts enable row level security;   -- no policies: nobody can read it through the API
revoke all on public.daily_counts from public, anon, authenticated;

create or replace function public.count_event(p_event text, p_key text default '')
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare k text := lower(coalesce(p_key, ''));
begin
  -- Only these events are counted; anything else is ignored.
  if p_event not in (
    -- website
    'visit', 'source', 'start', 'play_click',
    -- app (website and Android)
    'app_open', 'lang', 'exam', 'version', 'link_open', 'onboarded', 'started', 'finished',
    'guide', 'word_quiz', 'share', 'signin'
  ) then
    return;
  end if;
  if k !~ '^[a-z0-9_:.\-]{0,32}$' then k := 'other'; end if;
  insert into public.daily_counts as d (day, event, key, n)
  values ((now() at time zone 'utc')::date, p_event, k, 1)
  on conflict (day, event, key) do update set n = d.n + 1
  where d.n < 500000;   -- a ceiling so nobody can flood the numbers
end;
$$;
revoke all on function public.count_event(text, text) from public;
grant execute on function public.count_event(text, text) to anon, authenticated;

-- Day by day, last 30 days:      select * from counts_by_day;
create or replace view public.counts_by_day as
  select day, event, key, n from public.daily_counts
  where day >= (now() at time zone 'utc')::date - 30
  order by day desc, event, n desc;
revoke all on public.counts_by_day from public, anon, authenticated;

-- Totals for 7 days, 30 days and all time:   select * from counts_summary;
create or replace view public.counts_summary as
  select event, key,
         sum(n) filter (where day >= (now() at time zone 'utc')::date - 6)  as last_7_days,
         sum(n) filter (where day >= (now() at time zone 'utc')::date - 29) as last_30_days,
         sum(n) as all_time
  from public.daily_counts
  group by event, key
  order by event, all_time desc;
revoke all on public.counts_summary from public, anon, authenticated;
