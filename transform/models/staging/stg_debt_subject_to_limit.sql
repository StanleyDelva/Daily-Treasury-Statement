with typed as (
    select
        {{ typed_columns(source('raw', 'debt_subject_to_limit')) }}
    from {{ source('raw', 'debt_subject_to_limit') }}
)

select
    t.*,
    f.first_loaded_at as date_time_stamp
from typed as t
left join {{ ref('first_loaded') }} as f
    on f.table_name = 'debt_subject_to_limit'
    and f.record_date = t.record_date