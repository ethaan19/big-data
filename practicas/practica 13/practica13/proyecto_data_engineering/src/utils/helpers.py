import os

def load_env_variables(env_file=".env"):
    if not os.path.exists(env_file):
        return
    with open(env_file) as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                key, value = line.strip().split("=", 1)
                os.environ[key] = value