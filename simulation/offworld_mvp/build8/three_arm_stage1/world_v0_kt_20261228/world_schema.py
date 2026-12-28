"""Exact allow-list schemas for the noncanon body-year export."""
TARGETS=("SURFACE_INFRASTRUCTURE","ORBITAL_INFRASTRUCTURE","INSTITUTIONS","POPULATIONS","FLOWS","LOCAL_CAPACITY")
STATUSES=("PRESENT","NONE_HERE","NOT_MODELED")
S=None
def fields(names):return {k:S for k in names.split()}
PROJECT=fields("project_id body kind owner owner_type sponsor start_year commissioning_year decision_reference funding_source funding_decision_reference parent_project study_receipt study_observation asset_id install_event")
PROJECT.update(funding_transactions=[S],funding_receipts=[S],funding_source_projects=[S])
RECORD=fields("record_id body target kind project_id decision_reference owner owner_type sponsor funding_source funding_decision_reference start_year end_year capacity capital_invested capital_unit size_class family need quantity quantity_unit sale_transaction_ref destination_market destination_recorded reference_flight_days reference_direction reference_flight_days_status shipment_count trigger_sale_transaction")
RECORD.update(contributing_projects=[S],contributing_decisions=[S],contributing_sales=[S],limit_ids=[S])
NEED=fields("need demand capacity under_construction unmet delivered undelivered local_jobs new_capacity capacity_started unmet_after_commitment")
NEED.update(capacity_projects=[S],pending_projects=[S],new_projects=[S],prior_population_year=S,basis=S)
SETTINGS=fields("classification source_commit source_folder source_run canon_reference settlement_min_expected_residents settlement_min_classification original_occupied_min_expected_residents full_export_commit_limit_mib")
SETTINGS.update(size_breaks=[S],report_years=[S],brief_bodies=[S],brief_years=[S],sample_years=[S])
POP=fields("residents site_jobs inherited_service_jobs local_jobs housing_capacity founders births deaths departures required_import_tonnes settlement_label founding_year prior_population_year basis")
POP.update(founding_projects=[S],housing_projects=[S],base_job_projects=[S],local_job_projects=[S])
TARGET={"status":S,"records":[S]}
SNAP=fields("body year classification run_identity_sha256 run_settings_sha256 world_identity_sha256 world_settings_sha256")
SNAP.update(limit_ids=[S],targets={t:TARGET for t in TARGETS},population=POP,needs=[NEED],
    operating_projects=[S],pending_local_projects=[S],
    subtarget_statuses=fields("local_institutions ships shipment_journeys income_gap_migration cohorts imports_delivered precise_facility_location"),
    canon_comparison=fields("year population status label"))
LIMITS=[dict(fields("id wording source"),targets=[S])]
IDENTITY=fields("classification source_commit source_run world_id run_identity_sha256 run_settings_sha256 world_settings_sha256 limitations_sha256 generator_sha256 schema_sha256 world_identity_sha256")
def validate(obj,schema,path="root"):
    if schema is S:
        if type(obj) not in (str,int,bool,type(None)):
            raise ValueError("non-scalar at "+path)
    elif isinstance(schema,list):
        if not isinstance(obj,list):raise ValueError("not a list at "+path)
        for i,item in enumerate(obj):validate(item,schema[0],f"{path}[{i}]")
    else:
        if not isinstance(obj,dict) or set(obj)!=set(schema):
            raise ValueError("allow-list violation at "+path)
        for k,v in obj.items():validate(v,schema[k],path+"."+k)
