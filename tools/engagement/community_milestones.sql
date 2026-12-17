-- Theology Timeline Studio: opt-in community celebration strip + quiet community pulse (Wave 1, 2026-12-17)
-- Idempotent. Project ymfiguujvopxzylttafd. No public SELECT on the base table: user_id and id are never exposed.

create table if not exists public.community_milestones (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  display_name text not null,
  milestone_type text not null,
  milestone_key text not null,
  milestone_value int,
  created_at timestamptz not null default now()
);

alter table public.community_milestones drop constraint if exists cm_display_name_len;
alter table public.community_milestones add constraint cm_display_name_len check (char_length(trim(display_name)) between 2 and 24);
alter table public.community_milestones drop constraint if exists cm_display_name_chars;
alter table public.community_milestones add constraint cm_display_name_chars check (display_name ~ '^[A-Za-z0-9 _.-]+$');
alter table public.community_milestones drop constraint if exists cm_type;
alter table public.community_milestones add constraint cm_type check (milestone_type in ('streak', 'block', 'era', 'badge', 'audio_book'));
alter table public.community_milestones drop constraint if exists cm_key;
alter table public.community_milestones add constraint cm_key check (milestone_key ~ '^[a-z0-9][a-z0-9_.:-]{0,47}$');
alter table public.community_milestones drop constraint if exists cm_value;
alter table public.community_milestones add constraint cm_value check (milestone_value is null or milestone_value between 0 and 100000);

create index if not exists community_milestones_created_idx on public.community_milestones (created_at desc);
create index if not exists community_milestones_user_created_idx on public.community_milestones (user_id, created_at desc);

-- Lightweight profanity check (English and Spanish). Letters only, lowercased, common digit swaps undone.
create or replace function public.tts_display_name_is_clean(p_name text)
returns boolean
language sql
immutable
set search_path = ''
as $$
  select not exists (
    select 1
    from unnest(array[
      'fuck','fuk','shit','bitch','cunt','dickhead','cocksuck','pussy','asshole','bastard','whore','slut','faggot','nigg','retard',
      'rapist','porn','penis','vagina','boob','tits','jizz','dildo','nazi','hitler','satan','666','goddamn','wtf','stfu',
      'puta','puto','mierda','pendejo','cabron','chinga','verga','culero','marica','joder','zorra','pinche','carajo'
    ]) as w(word)
    where pg_catalog.translate(pg_catalog.lower(coalesce(p_name, '')), '013457@$ _.-', 'oieastas') like '%' || w.word || '%'
  );
$$;

create or replace function public.tts_community_milestones_guard()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
  v_day_start timestamptz := (pg_catalog.date_trunc('day', pg_catalog.now() at time zone 'utc')) at time zone 'utc';
begin
  new.display_name := pg_catalog.btrim(new.display_name);
  new.created_at := pg_catalog.now();
  if not public.tts_display_name_is_clean(new.display_name) then
    raise exception 'display_name not allowed' using errcode = '22023';
  end if;
  if exists (
    select 1 from public.community_milestones m
    where m.user_id = new.user_id and m.milestone_type = new.milestone_type and m.milestone_key = new.milestone_key
      and m.created_at >= v_day_start
  ) then
    raise exception 'milestone already shared today' using errcode = 'P0001';
  end if;
  if (select pg_catalog.count(*) from public.community_milestones m where m.user_id = new.user_id and m.created_at >= v_day_start) >= 5 then
    raise exception 'daily milestone limit reached' using errcode = 'P0001';
  end if;
  return new;
end;
$$;

drop trigger if exists community_milestones_guard on public.community_milestones;
create trigger community_milestones_guard before insert on public.community_milestones
  for each row execute function public.tts_community_milestones_guard();

alter table public.community_milestones enable row level security;

drop policy if exists community_milestones_select_own on public.community_milestones;
create policy community_milestones_select_own on public.community_milestones for select to authenticated
  using ((select auth.uid()) = user_id);
drop policy if exists community_milestones_insert_own on public.community_milestones;
create policy community_milestones_insert_own on public.community_milestones for insert to authenticated
  with check ((select auth.uid()) = user_id);
drop policy if exists community_milestones_delete_own on public.community_milestones;
create policy community_milestones_delete_own on public.community_milestones for delete to authenticated
  using ((select auth.uid()) = user_id);

revoke all on table public.community_milestones from anon, public;
revoke all on table public.community_milestones from authenticated;
grant select, insert, delete on table public.community_milestones to authenticated;

revoke all on function public.tts_community_milestones_guard() from public, anon, authenticated;

-- Public read: zero PII (no id, no user_id)
create or replace function public.get_public_community_milestones(p_limit int default 30)
returns table (display_name text, milestone_type text, milestone_key text, milestone_value int, created_at timestamptz)
language sql
stable
security definer
set search_path = public
as $$
  select m.display_name, m.milestone_type, m.milestone_key, m.milestone_value, m.created_at
  from public.community_milestones m
  order by m.created_at desc
  limit least(greatest(coalesce(p_limit, 30), 1), 30);
$$;
revoke all on function public.get_public_community_milestones(int) from public;
grant execute on function public.get_public_community_milestones(int) to anon, authenticated;

-- Quiet community pulse: aggregate counts for the last 7 days (zero PII).
-- active_readers = distinct signed-in readers whose synced progress changed in the last 7 days, or who shared a milestone.
create or replace function public.get_weekly_community_pulse()
returns json
language sql
stable
security definer
set search_path = public
as $$
  select json_build_object(
    'weekly_milestones', (select count(*)::int from public.community_milestones where created_at >= now() - interval '7 days'),
    'active_readers', (select count(*)::int from (
        select user_id from public.user_progress where updated_at >= now() - interval '7 days'
        union
        select user_id from public.community_milestones where created_at >= now() - interval '7 days') u)
  );
$$;
revoke all on function public.get_weekly_community_pulse() from public;
grant execute on function public.get_weekly_community_pulse() to anon, authenticated;
