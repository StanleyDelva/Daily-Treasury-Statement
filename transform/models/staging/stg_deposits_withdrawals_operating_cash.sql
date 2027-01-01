with source as (
    select * from {{ source('raw', 'deposits_withdrawals_operating_cash') }}
),

renamed as (
    select
        record_date::date as record_date,
        account_type,
        transaction_type,
        transaction_catg,
        transaction_catg_desc,
        transaction_today_amt::bigint as transaction_today_amt,  -- millions of dollars
        transaction_mtd_amt::bigint as transaction_mtd_amt,
        transaction_fytd_amt::bigint as transaction_fytd_amt,
        table_nbr,
        table_nm,
        src_line_nbr::int as src_line_nbr,
        record_fiscal_year::int as record_fiscal_year,
        record_fiscal_quarter::int as record_fiscal_quarter,
        record_calendar_year::int as record_calendar_year,
        record_calendar_quarter::int as record_calendar_quarter,
        record_calendar_month::int as record_calendar_month,
        record_calendar_day::int as record_calendar_day
    from source
)

select
    r.*,
    f.first_loaded_at as date_time_stamp
from renamed as r
left join {{ ref('first_loaded') }} as f
    on f.table_name = 'deposits_withdrawals_operating_cash'
    and f.record_date = r.record_date