import dagster as dg

daily_elt = dg.define_asset_job("daily_elt", selection=dg.AssetSelection.all())


@dg.definitions
def schedules():
    return dg.Definitions(
        jobs=[daily_elt],
        schedules=[
            dg.ScheduleDefinition(
                job=daily_elt,
                cron_schedule="0 18 * * 1-5",
                execution_timezone="America/New_York",
            )
        ],
        executor=dg.in_process_executor,  # DuckDB allows one writing process at a time
    )
