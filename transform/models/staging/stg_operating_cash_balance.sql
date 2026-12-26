select
    record_date::date as record_date,
    account_type,
    open_today_bal::bigint as open_today_bal,
    close_today_bal::bigint as close_today_bal,  -- null from April 18, 2022
    open_month_bal::bigint as open_month_bal
from {{ source('raw', 'operating_cash_balance') }}