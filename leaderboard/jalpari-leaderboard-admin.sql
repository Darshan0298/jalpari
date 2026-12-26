-- =====================================================================
-- Jalpari leaderboard: handy admin queries
-- Run any of these in Supabase > SQL Editor. Change the names in quotes.
-- =====================================================================

-- See the leaderboard (top 50)
select row_number() over (order by best_score desc, best_at) as rank,
       nickname, best_score, best_dist, runs, created_at
  from jalpari_players
 where best_score > 0
 order by best_score desc, best_at
 limit 50;

-- Remove a player completely (rude name, cheater, or they asked to be deleted)
-- delete from jalpari_players where lower(nickname) = lower('BadName');

-- Rename a player
-- update jalpari_players set nickname = 'NewName' where lower(nickname) = lower('OldName');

-- Reset one player's best score (keeps their name)
-- update jalpari_players set best_score = 0, best_dist = 0, best_at = null where lower(nickname) = lower('Name');

-- ---------- Stats (good SQL practice) ----------

-- How many players and runs in total
select (select count(*) from jalpari_players) as players,
       (select count(*) from jalpari_runs)    as runs;

-- Runs per day
select date_trunc('day', created_at)::date as day, count(*) as runs,
       count(distinct device_id) as players, round(avg(score)) as avg_score
  from jalpari_runs
 group by 1
 order by 1 desc;

-- Average and longest run
select round(avg(seconds)) as avg_seconds, max(seconds) as longest_seconds,
       round(avg(dist)) as avg_distance_m, max(dist) as farthest_m
  from jalpari_runs;

-- Who plays the most
select p.nickname, count(*) as runs, max(r.score) as best
  from jalpari_runs r join jalpari_players p using (device_id)
 group by p.nickname
 order by runs desc
 limit 20;
