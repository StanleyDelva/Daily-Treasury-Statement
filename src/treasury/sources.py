"""Daily Treasury Statement tables from the Fiscal Data API (no API key needed)."""

import dlt
from dlt.sources.helpers.rest_client import RESTClient
from dlt.sources.helpers.rest_client.paginators import PageNumberPaginator

BASE_URL = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/"

TABLES = (
    "operating_cash_balance",
    "deposits_withdrawals_operating_cash",
    "public_debt_transactions",
    "adjustment_public_debt_transactions_cash_basis",
    "debt_subject_to_limit",
    "inter_agency_tax_transfers",
    "income_tax_refunds_issued",
    "federal_tax_deposits",
    "short_term_cash_investments",
)


def _table(name: str):
    @dlt.resource(
        name=name,
        write_disposition="merge",
        merge_key="record_date",  # replace each reloaded day as a whole
    )
    def rows(
        # First run loads all history. Later runs reload the last 7 days plus anything new.
        record_date=dlt.sources.incremental(
            "record_date", initial_value="2005-10-03", lag=7, primary_key=()
        ),
    ):
        client = RESTClient(
            base_url=BASE_URL,
            paginator=PageNumberPaginator(
                base_page=1, page_param="page[number]", total_path="meta.'total-pages'"
            ),
            data_selector="data",
        )
        params = {
            "filter": f"record_date:gte:{record_date.last_value}",
            "sort": "record_date,src_line_nbr",  # fixed order, so pages don't overlap
            "page[size]": 10000,
        }
        for page in client.paginate(f"v1/accounting/dts/{name}", params=params):
            # The API sends missing values as the text "null"
            yield [
                {k: None if v == "null" else v for k, v in row.items()} for row in page
            ]

    return rows


@dlt.source
def daily_treasury_statement():
    return [_table(name) for name in TABLES]


if __name__ == "__main__":
    from treasury.settings import DUCKDB_PATH

    pipeline = dlt.pipeline(
        pipeline_name="daily_treasury_statement",
        dataset_name="raw",
        destination=dlt.destinations.duckdb(str(DUCKDB_PATH)),
    )
    print(pipeline.run(daily_treasury_statement()))
    print(pipeline.last_trace.last_normalize_info)
