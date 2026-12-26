-- =====================================================================
-- Jalpari leaderboard: Supabase setup
-- Paste this whole file into Supabase > SQL Editor > New query > Run.
-- Safe to run again: it only creates what is missing and replaces the
-- functions with the latest version.
-- =====================================================================

-- ---------- Tables ----------------------------------------------------

-- One row per player: their nickname and their best run (kept forever).
create table if not exists public.jalpari_players (
  device_id   uuid primary key,
  nickname    text not null,
  best_score  integer not null default 0,
  best_dist   integer not null default 0,
  runs        integer not null default 0,
  created_at  timestamptz not null default now(),
  best_at     timestamptz
);
create unique index if not exists jalpari_players_nickname_key
  on public.jalpari_players (lower(nickname));
create index if not exists jalpari_players_rank_idx
  on public.jalpari_players (best_score desc, best_at asc);

-- Every finished run, for stats (and SQL practice!).
create table if not exists public.jalpari_runs (
  id          bigint generated always as identity primary key,
  device_id   uuid not null references public.jalpari_players (device_id) on delete cascade,
  score       integer not null,
  dist        integer not null,
  seconds     integer not null,
  created_at  timestamptz not null default now()
);
create index if not exists jalpari_runs_device_idx on public.jalpari_runs (device_id);

-- One-time tickets handed out when a run starts. The server checks how
-- long the run really took, so nobody can post a huge score instantly.
create table if not exists public.jalpari_tickets (
  id          uuid primary key default gen_random_uuid(),
  device_id   uuid not null,
  started_at  timestamptz not null default now(),
  used        boolean not null default false
);
create index if not exists jalpari_tickets_device_idx on public.jalpari_tickets (device_id, started_at desc);

-- Lock the tables: players can only use the functions below, never read
-- or write the tables directly.
alter table public.jalpari_players enable row level security;
alter table public.jalpari_runs    enable row level security;
alter table public.jalpari_tickets enable row level security;
revoke all on public.jalpari_players, public.jalpari_runs, public.jalpari_tickets from anon, authenticated;

-- ---------- Nickname rules -------------------------------------------

create or replace function public.jalpari_name_problem(p_name text)
returns text
language plpgsql
immutable
set search_path = public
as $$
declare
  squashed text;
  bad text;
  banned text[] := array[
    'fuck','fuk','shit','bitch','cunt','dick','cock','pussy','porn','sex',
    'nigg','fag','slut','whore','rape','nazi','hitler','bastard','asshole',
    'chutiya','chutia','madarchod','mc','bhenchod','bc','behenchod','gandu',
    'randi','lund','lauda','loda','bhosdi','harami','kamina','admin'
  ];
begin
  if p_name is null or p_name !~ '^[A-Za-z0-9_-]{3,12}$' then
    return 'Use 3 to 12 letters, numbers, _ or -';
  end if;
  if p_name ~ '[0-9]{7,}' then
    return 'Please do not use a phone number';
  end if;
  squashed := regexp_replace(lower(p_name), '[^a-z0-9]', '', 'g');
  squashed := translate(squashed, '013457', 'oleast');
  foreach bad in array banned loop
    if length(bad) <= 2 then
      if squashed = bad then return 'Please pick a different name'; end if;
    elsif position(bad in squashed) > 0 then
      return 'Please pick a different name';
    end if;
  end loop;
  return null;
end;
$$;

-- ---------- Functions the game calls ---------------------------------

-- Pick or change a nickname. Returns {ok, name} or {ok:false, error}.
create or replace function public.jalpari_set_name(p_device uuid, p_name text)
returns json
language plpgsql
security definer
set search_path = public
as $$
declare
  problem text;
  clean text := btrim(coalesce(p_name, ''));
begin
  if p_device is null then
    return json_build_object('ok', false, 'error', 'Missing player id');
  end if;
  problem := public.jalpari_name_problem(clean);
  if problem is not null then
    return json_build_object('ok', false, 'error', problem);
  end if;
  if exists (select 1 from jalpari_players
             where lower(nickname) = lower(clean) and device_id <> p_device) then
    return json_build_object('ok', false, 'error', 'That name is taken. Try another!');
  end if;
  insert into jalpari_players (device_id, nickname) values (p_device, clean)
  on conflict (device_id) do update set nickname = excluded.nickname;
  return json_build_object('ok', true, 'name', clean);
end;
$$;

-- Called when a run starts. Returns a one-time ticket id.
create or replace function public.jalpari_start_run(p_device uuid)
returns json
language plpgsql
security definer
set search_path = public
as $$
declare
  t uuid;
begin
  if p_device is null then
    return json_build_object('ok', false, 'error', 'Missing player id');
  end if;
  if exists (select 1 from jalpari_tickets
             where device_id = p_device and started_at > now() - interval '2 seconds') then
    return json_build_object('ok', false, 'error', 'Too fast');
  end if;
  delete from jalpari_tickets
   where device_id = p_device and (used or started_at < now() - interval '3 hours');
  insert into jalpari_tickets (device_id) values (p_device) returning id into t;
  return json_build_object('ok', true, 'ticket', t);
end;
$$;

-- Called when a run ends. Checks the run, keeps the best score forever,
-- and returns {ok, best, rank, players, new_best}.
create or replace function public.jalpari_submit(p_device uuid, p_ticket uuid, p_score integer, p_dist integer)
returns json
language plpgsql
security definer
set search_path = public
as $$
declare
  tk record;
  pl record;
  secs numeric;
  is_new boolean := false;
  my_rank integer;
  total integer;
begin
  select * into pl from jalpari_players where device_id = p_device;
  if not found then
    return json_build_object('ok', false, 'error', 'Pick a nickname first');
  end if;

  select * into tk from jalpari_tickets
   where id = p_ticket and device_id = p_device and not used
   for update;
  if not found or tk.started_at < now() - interval '3 hours' then
    return json_build_object('ok', false, 'error', 'Run not found');
  end if;
  update jalpari_tickets set used = true where id = p_ticket;

  secs := extract(epoch from (now() - tk.started_at));
  -- Sanity checks: no negative numbers, no faster-than-possible swimming,
  -- no score far beyond what the distance allows.
  if p_score is null or p_dist is null or p_score < 0 or p_dist < 0
     or p_dist > secs * 75 + 100
     or p_score > p_dist * 40 + 3000 then
    return json_build_object('ok', false, 'error', 'Score rejected');
  end if;

  insert into jalpari_runs (device_id, score, dist, seconds)
  values (p_device, p_score, p_dist, round(secs)::integer);

  if p_score > pl.best_score then
    is_new := true;
    update jalpari_players
       set best_score = p_score, best_dist = p_dist, best_at = now(), runs = runs + 1
     where device_id = p_device;
  else
    update jalpari_players set runs = runs + 1 where device_id = p_device;
  end if;

  select best_score, best_at into pl from jalpari_players where device_id = p_device;
  select count(*) + 1 into my_rank from jalpari_players
   where best_score > pl.best_score
      or (best_score = pl.best_score and best_at < pl.best_at);
  select count(*) into total from jalpari_players where best_score > 0;

  return json_build_object('ok', true, 'best', pl.best_score, 'rank', my_rank,
                           'players', total, 'new_best', is_new);
end;
$$;

-- The all-time leaderboard (top 50) plus where this player stands.
create or replace function public.jalpari_leaderboard(p_device uuid default null, p_limit integer default 50)
returns json
language sql
stable
security definer
set search_path = public
as $$
  with ranked as (
    select device_id, nickname, best_score, best_dist,
           row_number() over (order by best_score desc, best_at asc) as rank
      from jalpari_players
     where best_score > 0
  )
  select json_build_object(
    'top', coalesce((select json_agg(json_build_object(
                       'rank', rank, 'name', nickname, 'score', best_score,
                       'dist', best_dist, 'me', device_id = p_device) order by rank)
                     from ranked where rank <= least(greatest(coalesce(p_limit, 50), 1), 100)), '[]'::json),
    'me', (select json_build_object('rank', rank, 'name', nickname, 'score', best_score, 'dist', best_dist)
             from ranked where device_id = p_device),
    'players', (select count(*) from ranked)
  );
$$;

-- Only these four functions are open to the game.
revoke execute on function public.jalpari_name_problem(text) from public, anon, authenticated;
grant execute on function public.jalpari_set_name(uuid, text) to anon, authenticated;
grant execute on function public.jalpari_start_run(uuid) to anon, authenticated;
grant execute on function public.jalpari_submit(uuid, uuid, integer, integer) to anon, authenticated;
grant execute on function public.jalpari_leaderboard(uuid, integer) to anon, authenticated;
