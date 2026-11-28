-- Punctuality by station and train type: the headline table for the dashboard.

select
    station_code,
    train_type,
    count(*)                                         as trains,
    round(avg(delay_min), 2)                         as avg_delay_min,
    round(quantile_cont(delay_min, 0.5), 1)          as median_delay_min,
    round(quantile_cont(delay_min, 0.9), 1)          as p90_delay_min,
    round(100 * avg(on_time_5min::int), 1)           as pct_on_time_5min,
    round(100 * avg(on_time_10min::int), 1)          as pct_on_time_10min
from {{ ref('fct_train_delays') }}
group by 1, 2
order by trains desc
