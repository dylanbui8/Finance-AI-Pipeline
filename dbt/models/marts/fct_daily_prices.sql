select
    price_id,
    ticker,
    trade_date,
    open, high, low, close, volume,
    daily_return,
    avg(close) over w20 as ma_20,
    avg(close) over w50 as ma_50,
    stddev_samp(daily_return) over w20 * sqrt(252) as volatility_20d,
    (volume - avg(volume) over w20) / nullif(stddev_samp(volume) over w20, 0) as volume_zscore
from {{ ref('int_daily_returns') }}
window
    w20 as (partition by ticker order by trade_date rows between 19 preceding and current row),
    w50 as (partition by ticker order by trade_date rows between 49 preceding and current row)
