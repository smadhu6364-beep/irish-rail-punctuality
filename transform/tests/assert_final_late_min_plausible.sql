-- Fails if any final delay is outside a plausible range.
-- Catches the midnight rollover bug (Late reported as ~+/-1440) coming back.
-- Upper bound 600 min (10 h late). Lower bound -240: the API reports a few
-- trains as 1-3.5 h "early" when they are seen hours before they run
-- (13 rows, Dec 2026). These are artefacts, but they do not move any
-- published number because delay_min counts early trains as 0.
select train_date, train_code, station_code, final_late_min
from {{ ref('int_train_station_final') }}
where final_late_min < -240 or final_late_min > 600
