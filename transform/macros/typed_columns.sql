{# List every column of a raw Treasury table, converting each from text by its name. #}
{% macro typed_columns(relation) -%}
    {%- set ns = namespace(lines=[]) -%}
    {%- for col in adapter.get_columns_in_relation(relation) if not col.name.startswith('_dlt') -%}
        {%- if col.name == 'record_date' -%}
            {%- set type = 'date' -%}
        {%- elif col.name.endswith('_amt') or col.name.endswith('_bal') -%}
            {%- set type = 'bigint' -%}
        {%- elif col.name.startswith('record_') or col.name == 'src_line_nbr' -%}
            {%- set type = 'int' -%}
        {%- else -%}
            {%- set type = none -%}
        {%- endif -%}
        {%- set line = col.name ~ '::' ~ type ~ ' as ' ~ col.name if type else col.name -%}
        {%- do ns.lines.append(line) -%}
    {%- endfor -%}
    {{ ns.lines | join(',\n        ') if ns.lines else '*' }}
{%- endmacro %}