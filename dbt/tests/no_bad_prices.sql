select *
from {{ ref('stg_prices') }}
where close <= 0 or high < low
