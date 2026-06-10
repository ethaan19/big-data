import yaml
import psycopg2

def get_db_connection(config_path):
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    db_conf = config['database']
    conn = psycopg2.connect(
        host=db_conf['host'],
        port=db_conf['port'],
        user=db_conf['user'],
        password=db_conf['password'],
        dbname=db_conf['dbname']
    )
    return conn