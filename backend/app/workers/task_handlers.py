import time


def process_email_simulation(payload: dict) -> dict:
    time.sleep(5)
    return {
        "message": "Email simulation completed",
        "recipient": payload.get("recipient"),
        "subject": payload.get("subject"),
    }


def process_report_generation(payload: dict) -> dict:
    time.sleep(7)
    return {
        "message": "Report generated successfully",
        "report_name": payload.get("report_name", "default_report"),
    }


def process_file_processing(payload: dict) -> dict:
    time.sleep(6)
    return {
        "message": "File processed successfully",
        "file_name": payload.get("file_name"),
    }


def process_data_transformation(payload: dict) -> dict:
    time.sleep(4)
    return {
        "message": "Data transformation completed",
        "records_processed": payload.get("records", 0),
    }