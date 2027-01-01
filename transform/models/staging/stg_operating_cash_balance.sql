with typed as (
    select
        {{ typed_columns(source('raw', 'operating_cash_balance')) }}
    from {{ source('raw', 'operating_cash_balance') }}
)

select
    t.*,
    f.first_loaded_at as date_time_stamp
from typed as t
left join {{ ref('first_loaded') }} as f
    on f.table_name = 'operating_cash_balance'
    and f.record_date = t.record_date