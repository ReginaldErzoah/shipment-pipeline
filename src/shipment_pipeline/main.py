from pathlib import Path

from shipment_pipeline.extract import extract_shipments
from shipment_pipeline.validate import validate_shipments
from shipment_pipeline.transform import transform_shipments
from shipment_pipeline.load import load_shipments


def main():

    project_root = Path(__file__).resolve().parents[2]

    raw_date = project_root/"data"/"raw"/"ghana_logistics_shipments.csv"

    processed_data = project_root/"data"/"processed"/"processed_shipments.csv"
