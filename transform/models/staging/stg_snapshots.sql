-- One row per train, per station, per snapshot, with clean types.
--
-- Notes on the raw API fields:
--   * Late is minutes late (negative = early).
--   * Day rollover: for trains running across midnight the API sometimes
--     compares times on the wrong day and reports Late as about +1440
--     (e.g. 1441 = 1 min late) or about -1440 (e.g. -1437 = 3 min late).
--     No real train is 23 hours late or early, so any |Late| >= 1380
--     (23 h) is shifted back by one day (1440 min). Found and fixed 23 Dec 2026.
--   * Scharrival / Schdepart are "00:00" when they do not apply
--     (a train has no arrival at its origin and no departure at its destination).
--   * Times are Irish local time; snapshot_utc is UTC.

with raw as (

    select *
    from read_csv(
        '{{ var("raw_glob") }}',
        header = true,
        all_varchar = true,
        filename = true
    )

),

typed as (

    select
        cast(snapshot_utc as timestamptz)                    as snapshot_at,
        trim(Traincode)                                      as train_code,
        Stationcode                                          as station_code,
        strptime(Traindate, '%d %b %Y')::date                as train_date,
        Origin                                               as origin,
        Destination                                          as destination,
        Status                                               as status,
        Lastlocation                                         as last_location,
        try_cast(Duein as integer)                           as due_in_min,
        case
            when try_cast(Late as integer) >= 1380  then try_cast(Late as integer) - 1440
            when try_cast(Late as integer) <= -1380 then try_cast(Late as integer) + 1440
            else try_cast(Late as integer)
        end                                                  as late_min,
        try_cast(Late as integer)                            as late_min_raw,
        nullif(Scharrival, '00:00')                          as sched_arrival_hhmm,
        nullif(Schdepart,  '00:00')                          as sched_depart_hhmm,
        Origintime                                           as origin_hhmm,
        Direction                                            as direction,
        -- The API mixes service names and rolling-stock codes
        -- (DART, DART10, ICR, DMU, MK4, DD/90, Train). Group them so
        -- every DART unit counts as DART and everything else as rail.
        case
            when Traintype ilike 'DART%' then 'DART'
            when Traintype is null then 'Unknown'
            else 'Intercity & Commuter'
        end                                                  as train_type,
        Traintype                                            as train_type_raw,
        Locationtype                                         as location_type,
        filename                                             as source_file
    from raw

)

select
    *,
    -- The station event we care about: departure if there is one, else arrival.
    coalesce(sched_depart_hhmm, sched_arrival_hhmm)          as sched_event_hhmm,
    -- Origin (O), Stop (S), Destination (D), or Timing point (T).
    case location_type
        when 'O' then 'origin'
        when 'S' then 'stop'
        when 'D' then 'destination'
        when 'T' then 'timing point'
        else 'unknown'
    end                                                      as stop_role
from typed
where train_code is not null
