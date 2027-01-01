from pathlib import Path

from shipment_pipeline.extract import extract_shipments
from shipment_pipeline.validate import validate_shipments
from shipment_pipeline.transform import transform_shipments
from shipment_pipeline.load import load_shipments


def main():

    project_root = Path(__file__).resolve().parents[2]

    raw_data = project_root/"data"/"raw"/"ghana_logistics_shipments.csv"

    processed_data = project_root/"data"/"processed"/"processed_shipments.csv"

    extracted_shipments = extract_shipments(raw_data)

    valid_shipments,invalid_shipments = validate_shipments(extracted_shipments)

    transformed_shipments = transform_shipments(valid_shipments)

    load_shipments(transformed_shipments,processed_data)


if __name__ == "__main__":
    main()
