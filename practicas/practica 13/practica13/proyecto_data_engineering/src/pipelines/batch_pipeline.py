from src.ingestion.database_connectors import get_db_connection
from src.utils.logging import log_info, log_error

def run_batch_pipeline(config_path="config/dev.yaml"):
    log_info("Iniciando batch pipeline")
    conn = get_db_connection(config_path)
    cur = conn.cursor()
    cur.execute("SELECT * FROM students;")
    data = cur.fetchall()
    log_info(f"Registros extraídos: {len(data)}")
    # Aquí irían transformaciones y cargas (ETL)
    conn.close()
    log_info("Batch pipeline finalizado")