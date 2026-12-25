\getenv ai_password AI_DB_PASSWORD
CREATE ROLE ai_reader WITH LOGIN PASSWORD :'ai_password';
GRANT SELECT ON ALL TABLES IN SCHEMA public TO ai_reader;
ALTER ROLE ai_reader SET statement_timeout = '5s';
