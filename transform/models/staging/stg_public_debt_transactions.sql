with typed as (
    select
        {{ typed_columns(source('raw', 'public_debt_transactions')) }}
    from {{ source('raw', 'public_debt_transactions') }}
)

select
    t.*,
    f.first_loaded_at as date_time_stamp
from typed as t
left join {{ ref('first_loaded') }} as f
    on f.table_name = 'public_debt_transactions'
    and f.record_date = t.record_date