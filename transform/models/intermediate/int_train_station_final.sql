-- One row per train, per station, per day: the last delay we saw for it.
--
-- A train shows up on a board in many snapshots as it gets closer.
-- We keep the latest snapshot where the train was actually moving,
-- because "No Information" rows are trains that have not left their
-- origin yet and always report 0 minutes late, which would hide delays.

with moving as (

    select *
    from {{ ref('stg_snapshots') }}
    where status is not null
      and status <> 'No Information'
      and late_min is not null

),

ranked as (

    select
        *,
        row_number() over (
            partition by train_date, train_code, station_code
            order by snapshot_at desc
        )                                   as rn,
        count(*) over (
            partition by train_date, train_code, station_code
        )                                   as times_seen
    from moving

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
    late_min                                as final_late_min,
    snapshot_at                             as last_seen_at,
    times_seen
from ranked
where rn = 1
