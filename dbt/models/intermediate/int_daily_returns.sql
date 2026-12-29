select
    *,
    close / lag(close) over (partition by ticker order by trade_date) - 1 as daily_return
from {{ ref('stg_prices') }}
