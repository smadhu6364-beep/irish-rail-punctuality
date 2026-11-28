-- Analysis-ready delays: one row per train per station per day,
-- with the time-of-day and punctuality flags the stats tests use.

with base as (

    select *
    from {{ ref('int_train_station_final') }}
    where sched_event_hhmm is not null

)

select
    train_date,
    train_code,
    station_code,
    origin,
    destination,
    train_type,
    direction,
    stop_role,
    sched_event_hhmm,
    cast(split_part(sched_event_hhmm, ':', 1) as integer)          as sched_hour,
    dayname(train_date)                                            as weekday,
    dayofweek(train_date) in (0, 6)                                as is_weekend,
    -- Morning and evening commuter peaks on weekdays.
    (dayofweek(train_date) between 1 and 5)
      and (cast(split_part(sched_event_hhmm, ':', 1) as integer) between 7 and 9
           or cast(split_part(sched_event_hhmm, ':', 1) as integer) between 16 and 18)
                                                                   as is_peak,
    final_late_min,
    greatest(final_late_min, 0)                                    as delay_min,
    final_late_min <= 5                                            as on_time_5min,
    final_late_min <= 10                                           as on_time_10min,
    times_seen
from base
