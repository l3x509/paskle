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
