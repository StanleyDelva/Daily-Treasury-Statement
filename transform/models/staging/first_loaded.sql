{{ config(materialized='incremental', full_refresh=false) }}

{% set tables = [
    'operating_cash_balance',
    'deposits_withdrawals_operating_cash',
    'public_debt_transactions',
    'adjustment_public_debt_transactions_cash_basis',
    'debt_subject_to_limit',
    'inter_agency_tax_transfers',
    'income_tax_refunds_issued',
    'federal_tax_deposits',
    'short_term_cash_investments',
] %}

with loaded as (
    {% for table in tables %}
    select
        '{{ table }}' as table_name,
        r.record_date::date as record_date,
        min(l.inserted_at) as first_loaded_at
    from {{ source('raw', table) }} as r
    join {{ source('raw', '_dlt_loads') }} as l on r._dlt_load_id = l.load_id
    group by all
    {% if not loop.last %}union all{% endif %}
    {% endfor %}
)

select * from loaded
{% if is_incremental() %}
-- only add dates not seen before, so existing timestamps never change
anti join {{ this }} as seen using (table_name, record_date)
{% endif %}