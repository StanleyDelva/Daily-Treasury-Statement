import dagster as dg
from dagster_dbt import DbtCliResource, DbtProject, dbt_assets

from treasury.settings import DBT_DIR

project = DbtProject(project_dir=DBT_DIR)
project.prepare_if_dev()
if not project.manifest_path.exists():
    project.preparer.prepare(project)


@dbt_assets(manifest=project.manifest_path, project=project)
def dbt_models(context: dg.AssetExecutionContext, dbt: DbtCliResource):
    yield from dbt.cli(["build"], context=context).stream()


@dg.definitions
def transform():
    return dg.Definitions(
        assets=[dbt_models], resources={"dbt": DbtCliResource(project_dir=project)}
    )
