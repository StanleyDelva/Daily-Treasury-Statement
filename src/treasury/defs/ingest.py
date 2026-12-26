import dagster as dg
import dlt
from dagster_dlt import DagsterDltResource, DagsterDltTranslator, dlt_assets
from dagster_dlt.translator import DltResourceTranslatorData

from treasury.settings import DUCKDB_PATH
from treasury.sources import daily_treasury_statement


class RawTranslator(DagsterDltTranslator):
    def get_asset_spec(self, data: DltResourceTranslatorData) -> dg.AssetSpec:
        spec = super().get_asset_spec(data)
        return spec.replace_attributes(
            key=dg.AssetKey(["raw", data.resource.name]), deps=[], group_name="raw"
        )


@dlt_assets(
    dlt_source=daily_treasury_statement(),
    dlt_pipeline=dlt.pipeline(
        pipeline_name="daily_treasury_statement",
        dataset_name="raw",
        destination=dlt.destinations.duckdb(str(DUCKDB_PATH)),
    ),
    name="daily_treasury_statement",
    dagster_dlt_translator=RawTranslator(),
)
def treasury_assets(context: dg.AssetExecutionContext, dlt: DagsterDltResource):
    yield from dlt.run(context=context)


@dg.definitions
def ingest():
    return dg.Definitions(
        assets=[treasury_assets], resources={"dlt": DagsterDltResource()}
    )
