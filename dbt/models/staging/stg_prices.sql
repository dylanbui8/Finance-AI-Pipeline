with source as (
    select * from {{ source('raw', 'prices') }}
),

cleaned as (
    select
        ticker,
        cast("date" as date)     as trade_date,
        cast(open as double)     as open,
        cast(high as double)     as high,
        cast(low as double)      as low,
        cast(close as double)    as close,
        cast(volume as bigint)   as volume
    from source
    where close is not null
)

select
    ticker || '_' || cast(trade_date as varchar) as price_id,
    *
from cleaned
qualify row_number() over (partition by ticker, trade_date order by trade_date) = 1
